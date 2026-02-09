from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "honeypot.db")

app = FastAPI(title="SSH Honeypot API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.get("/api/attempts")
def get_attempts(limit: int = 100, offset: int = 0):
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT * FROM attempts ORDER BY attempted_at DESC LIMIT ? OFFSET ?",
            (limit, offset)
        ).fetchall()
        total = conn.execute("SELECT COUNT(*) FROM attempts").fetchone()[0]
    return {"total": total, "attempts": [dict(r) for r in rows]}


@app.get("/api/stats")
def get_stats():
    with get_conn() as conn:
        total = conn.execute("SELECT COUNT(*) FROM attempts").fetchone()[0]
        unique_ips = conn.execute("SELECT COUNT(DISTINCT ip) FROM attempts").fetchone()[0]

        top_users = conn.execute(
            "SELECT username, COUNT(*) as count FROM attempts GROUP BY username ORDER BY count DESC LIMIT 10"
        ).fetchall()
        top_passwords = conn.execute(
            "SELECT password, COUNT(*) as count FROM attempts GROUP BY password ORDER BY count DESC LIMIT 10"
        ).fetchall()
        top_ips = conn.execute(
            "SELECT ip, country, city, COUNT(*) as count FROM attempts GROUP BY ip ORDER BY count DESC LIMIT 10"
        ).fetchall()
        top_countries = conn.execute(
            "SELECT country, COUNT(*) as count FROM attempts WHERE country != '' GROUP BY country ORDER BY count DESC LIMIT 10"
        ).fetchall()
        by_hour = conn.execute(
            "SELECT strftime('%H', attempted_at) as hour, COUNT(*) as count FROM attempts GROUP BY hour ORDER BY hour"
        ).fetchall()

    return {
        "total_attempts": total,
        "unique_ips": unique_ips,
        "top_usernames": [dict(r) for r in top_users],
        "top_passwords": [dict(r) for r in top_passwords],
        "top_ips": [dict(r) for r in top_ips],
        "top_countries": [dict(r) for r in top_countries],
        "attempts_by_hour": [dict(r) for r in by_hour],
    }


@app.get("/health")
def health():
    return {"status": "ok"}
