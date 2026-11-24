import sqlite3
from pathlib import Path

DEFAULT_DB = Path.home() / ".register" / "register.db"

table = ("""
CREATE TABLE IF NOT EXISTS records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL ,
    category TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'active',
    create_at TEXT NOT NULL DEFAULT (date('now'))
);
""")

def connect(path = DEFAULT_DB):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute(table)
    return conn