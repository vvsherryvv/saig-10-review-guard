"""Optional local snapshots. Each browser owns a separate daily journal."""

import json
import sqlite3
from contextlib import closing
from pathlib import Path


class Journal:
    def __init__(self, path: Path):
        self.path = path

    def connect(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        db = sqlite3.connect(self.path, timeout=5)
        db.execute("""CREATE TABLE IF NOT EXISTS journals (
            browser TEXT NOT NULL, day TEXT NOT NULL, entries TEXT NOT NULL,
            report TEXT NOT NULL, PRIMARY KEY (browser, day))""")
        return db

    def load(self, browser: str, day: str):
        with closing(self.connect()) as db:
            row = db.execute(
                "SELECT entries, report FROM journals WHERE browser=? AND day=?",
                (browser, day),
            ).fetchone()
            return {"entries": json.loads(row[0]), "report": row[1]} if row else None

    def save(self, browser: str, day: str, entries: list, report: str):
        with closing(self.connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            current = db.execute(
                "SELECT entries FROM journals WHERE browser=? AND day=?", (browser, day)
            ).fetchone()
            if current:
                previous = json.loads(current[0])
                if entries[: len(previous)] != previous:
                    raise ValueError("复核历史不一致，已保留原归档")
            db.execute(
                "INSERT OR REPLACE INTO journals VALUES(?,?,?,?)",
                (browser, day, json.dumps(entries, ensure_ascii=False), report),
            )
