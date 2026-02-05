import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "honeypot.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS attempts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ip TEXT NOT NULL,
    port INTEGER NOT NULL,
    username TEXT NOT NULL,
    password TEXT NOT NULL,
    attempted_at TEXT DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ','now')),
    country TEXT,
    city TEXT,
    user_agent TEXT
);
"""


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_conn() as conn:
        conn.executescript(SCHEMA)


def log_attempt(ip: str, port: int, username: str, password: str, country: str = None, city: str = None):
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO attempts (ip, port, username, password, country, city) VALUES (?,?,?,?,?,?)",
            (ip, port, username, password, country, city),
        )
