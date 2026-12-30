import sqlite3
from pathlib import Path

def build_db(db_path, sql_files):
    db_file = Path(db_path)

    db_file.parent.mkdir(parents=True, exist_ok=True)
    if db_file.exists():
        db_file.unlink()

    conn = sqlite3.connect(db_file)
    try:
        for sql_file in sql_files:
            sql_text = Path(sql_file).read_text(encoding="utf-8")
            conn.executescript(sql_text)
        conn.commit()
    finally:
        conn.close()

if __name__ == "__main__":
    build_db("quest.db", ["db/schema.sql", "db/seed.sql"])
