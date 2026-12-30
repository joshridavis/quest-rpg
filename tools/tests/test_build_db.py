from pathlib import Path
import sqlite3

from tools.build_db import build_db

def test_build_db_creates_heroes_with_seeded_rows(tmp_path: Path) -> None:
    repo_root = Path(__file__).resolve().parents[2]
    db_path = tmp_path / "quest.db"
    sql_files = [
        repo_root / "db" / "schema.sql",
        repo_root / "db" / "seed.sql",
    ]

    build_db(db_path, sql_files)

    conn = sqlite3.connect(db_path)
    try:
        row_count = conn.execute("SELECT COUNT(*) FROM heroes").fetchone()[0]
    finally:
        conn.close()

    assert row_count == 3