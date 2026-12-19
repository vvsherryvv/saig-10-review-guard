from uuid import uuid4

from fastapi import FastAPI
from fastapi.testclient import TestClient

from backend.app.api import journals
from backend.app.repositories.reviews import Journal


def test_journal_api(tmp_path, monkeypatch):
    monkeypatch.setattr(journals, "journal", Journal(tmp_path / "reviews.db"))
    app = FastAPI()
    app.include_router(journals.router)
    key = dict(browser=str(uuid4()), day="2026-12-19")
    entry = dict(i=0, action="确认", shift="一席", note="已核实", at="15:00")
    with TestClient(app) as client:
        assert client.post("/api/journals/read", json=key).json() is None
        snapshot = dict(**key, entries=[entry], report="日报")
        assert client.post("/api/journals/save", json=snapshot).json() == {"saved": 1}
        assert client.post("/api/journals/read", json=key).json()["entries"] == [entry]
        entry["note"] = "改写"
        assert client.post("/api/journals/save", json=snapshot).status_code == 409
        entry["i"] = 9
        assert client.post("/api/journals/save", json=snapshot).status_code == 422
