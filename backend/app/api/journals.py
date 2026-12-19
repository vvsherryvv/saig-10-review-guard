from datetime import date
from typing import Literal
from uuid import UUID

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from ..core.paths import root
from ..repositories.reviews import Journal

router = APIRouter(prefix="/api/journals")
journal = Journal(root / "runtime_data/reviews.sqlite3")


class Entry(BaseModel):
    i: int = Field(ge=0, le=8)
    action: Literal["确认", "已处置", "误报"]
    shift: str = Field(min_length=1, max_length=20)
    note: str = Field(min_length=1, max_length=150)
    at: str = Field(min_length=1, max_length=80)


class Key(BaseModel):
    browser: UUID
    day: date


class Snapshot(Key):
    entries: list[Entry] = Field(min_length=1, max_length=5000)
    report: str = Field(max_length=2000000)


@router.post("/read")
def read(key: Key):
    return journal.load(str(key.browser), key.day.isoformat())


@router.post("/save")
def save(data: Snapshot):
    try:
        journal.save(
            str(data.browser),
            data.day.isoformat(),
            [e.model_dump() for e in data.entries],
            data.report,
        )
    except ValueError as exc:
        raise HTTPException(409, str(exc)) from exc
    return {"saved": len(data.entries)}
