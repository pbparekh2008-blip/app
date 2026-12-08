"""
db.py - FILE 1 of 4: the connection.
The only place that knows where the SQLite file lives.
Imported by: schema.py, users.py, records.py
"""

import sqlite3

DB_PATH = "app.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # access columns by name
    return conn
