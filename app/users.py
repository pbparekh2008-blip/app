import sqlite3
from dataclasses import dataclass
from typing import Optional

import bcrypt

from db import get_connection  # <-- connector to db.py


@dataclass
class User:
    id: int
    username: str


class UserService:
    """bcrypt puts a random salt inside the hash, so one value per user is
    enough. checkpw() re-hashes the attempt with that salt and compares.
    Queries use ? placeholders to prevent SQL injection."""

    MIN_PASSWORD_LENGTH = 8

    def register(self, username: str, password: str) -> tuple[bool, str]:
        username = username.strip()
        if not username:
            return False, "Username cannot be empty."
        if len(password) < self.MIN_PASSWORD_LENGTH:
            return False, f"Password must be at least {self.MIN_PASSWORD_LENGTH} characters."

        hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
        try:
            with get_connection() as conn:
                conn.execute(
                    "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                    (username, hashed),
                )
            return True, "Account created. You can now log in."
        except sqlite3.IntegrityError:  # UNIQUE constraint on username
            return False, "That username is already taken."

    def login(self, username: str, password: str) -> Optional[User]:
        with get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM users WHERE username = ?", (username.strip(),)
            ).fetchone()
        if row and bcrypt.checkpw(password.encode("utf-8"), row["password_hash"]):
            return User(id=row["id"], username=row["username"])
        return None