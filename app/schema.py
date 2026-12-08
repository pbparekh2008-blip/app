"""
schema.py - FILE 2 of 4: the tables.
CONNECTOR: uses get_connection() from db.py.
Called once at start-up by app.py. Adapt the records columns to YOUR data.
"""

from db import get_connection  # <-- connector to db.py


def create_tables() -> None:
    with get_connection() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS users (
                   id            INTEGER PRIMARY KEY AUTOINCREMENT,
                   username      TEXT NOT NULL UNIQUE,
                   password_hash BLOB NOT NULL
               )"""
        )
        conn.execute(
            """CREATE TABLE IF NOT EXISTS records (
                   id       INTEGER PRIMARY KEY AUTOINCREMENT,
                   category TEXT,
                   label    TEXT,
                   value    REAL
               )"""
        )
