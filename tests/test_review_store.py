import pytest

from backend.app.repositories.reviews import Journal


def test_reopen_and_isolate_daily_records(tmp_path):
    path = tmp_path / "reviews.db"
    log = [{"note": "值班员 O'Brien"}]
    Journal(path).save("A", "2026-12-19", log, "日报")
    archive = Journal(path)
    assert archive.load("A", "2026-12-19") == {"entries": log, "report": "日报"}
    assert archive.load("B", "2026-12-19") is None
    assert archive.load("A", "2026-12-20") is None


def test_stale_write_cannot_erase_history(tmp_path):
    archive = Journal(tmp_path / "reviews.db")
    archive.save("A", "2026-12-19", [1, 2], "new")
    with pytest.raises(ValueError):
        archive.save("A", "2026-12-19", [1], "old")
    assert archive.load("A", "2026-12-19")["report"] == "new"
