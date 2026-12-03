"""SQLite database layer for SyllabusFlow AI."""
import sqlite3
import json
import time
import os
from config import DB_PATH, LOCKOUT_MINUTES


def _conn() -> sqlite3.Connection:
    con = sqlite3.connect(DB_PATH, check_same_thread=False)
    con.row_factory = sqlite3.Row
    return con


def init_db():
    """Create all tables if they don't exist."""
    with _conn() as con:
        con.executescript("""
            CREATE TABLE IF NOT EXISTS users (
                id            TEXT PRIMARY KEY,
                pin_hash      TEXT NOT NULL,
                pin_salt      TEXT NOT NULL,
                locked_until  REAL DEFAULT 0,
                wrong_attempts INTEGER DEFAULT 0,
                created_at    REAL
            );

            CREATE TABLE IF NOT EXISTS plans (
                user_id    TEXT PRIMARY KEY,
                data       TEXT,
                updated_at REAL
            );

            CREATE TABLE IF NOT EXISTS events (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id    TEXT NOT NULL,
                topic_idx  INTEGER NOT NULL DEFAULT 0,
                event_type TEXT NOT NULL,
                value      TEXT DEFAULT '',
                created_at REAL
            );

            CREATE TABLE IF NOT EXISTS tutor_history (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id    TEXT NOT NULL,
                topic_idx  INTEGER NOT NULL DEFAULT 0,
                role       TEXT NOT NULL,
                content    TEXT NOT NULL,
                created_at REAL
            );
        """)


def migrate_legacy_json(path: str):
    """Import old history.json if it exists, then delete it."""
    if not os.path.exists(path):
        return
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        # Expect data to be a dict with optional keys: plan, events, tutor_history
        # Try to do a best-effort import
        if isinstance(data, dict):
            user_id = data.get("user_id", "legacy")
            plan = data.get("plan")
            if plan:
                save_plan(user_id, plan)
            for ev in data.get("events", []):
                log_event(
                    ev.get("user_id", user_id),
                    ev.get("topic_idx", 0),
                    ev.get("event_type", "unknown"),
                    ev.get("value", ""),
                )
            for msg in data.get("tutor_history", []):
                save_tutor_message(
                    msg.get("user_id", user_id),
                    msg.get("topic_idx", 0),
                    msg.get("role", "user"),
                    msg.get("content", ""),
                )
        os.remove(path)
    except Exception:
        pass


# ---------------------------------------------------------------------------
# Users
# ---------------------------------------------------------------------------

def user_exists(user_id: str) -> bool:
    with _conn() as con:
        row = con.execute("SELECT 1 FROM users WHERE id = ?", (user_id,)).fetchone()
    return row is not None


def create_user(user_id: str, pin_hash: str, pin_salt: str):
    with _conn() as con:
        con.execute(
            "INSERT INTO users (id, pin_hash, pin_salt, locked_until, wrong_attempts, created_at) VALUES (?,?,?,0,0,?)",
            (user_id, pin_hash, pin_salt, time.time()),
        )


def get_user(user_id: str) -> dict | None:
    with _conn() as con:
        row = con.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    if row is None:
        return None
    return dict(row)


def record_wrong_attempt(user_id: str):
    """Increment wrong_attempts; lock account if threshold reached."""
    with _conn() as con:
        con.execute(
            "UPDATE users SET wrong_attempts = wrong_attempts + 1 WHERE id = ?",
            (user_id,),
        )
        row = con.execute("SELECT wrong_attempts FROM users WHERE id = ?", (user_id,)).fetchone()
        if row and row["wrong_attempts"] >= 5:
            locked_until = time.time() + LOCKOUT_MINUTES * 60
            con.execute(
                "UPDATE users SET locked_until = ? WHERE id = ?",
                (locked_until, user_id),
            )


def reset_wrong_attempts(user_id: str):
    with _conn() as con:
        con.execute(
            "UPDATE users SET wrong_attempts = 0, locked_until = 0 WHERE id = ?",
            (user_id,),
        )


# ---------------------------------------------------------------------------
# Plans
# ---------------------------------------------------------------------------

def save_plan(user_id: str, plan_dict: dict):
    data = json.dumps(plan_dict) if plan_dict else "{}"
    with _conn() as con:
        con.execute(
            "INSERT INTO plans (user_id, data, updated_at) VALUES (?,?,?) "
            "ON CONFLICT(user_id) DO UPDATE SET data=excluded.data, updated_at=excluded.updated_at",
            (user_id, data, time.time()),
        )


def load_plan(user_id: str) -> dict | None:
    with _conn() as con:
        row = con.execute("SELECT data FROM plans WHERE user_id = ?", (user_id,)).fetchone()
    if row is None:
        return None
    try:
        data = json.loads(row["data"])
        return data if data else None
    except Exception:
        return None


# ---------------------------------------------------------------------------
# Events
# ---------------------------------------------------------------------------

def log_event(user_id: str, topic_idx: int, event_type: str, value: str = ""):
    with _conn() as con:
        con.execute(
            "INSERT INTO events (user_id, topic_idx, event_type, value, created_at) VALUES (?,?,?,?,?)",
            (user_id, topic_idx, event_type, value, time.time()),
        )


def get_events(user_id: str) -> list[dict]:
    with _conn() as con:
        rows = con.execute(
            "SELECT * FROM events WHERE user_id = ? ORDER BY created_at ASC",
            (user_id,),
        ).fetchall()
    return [dict(r) for r in rows]


def get_topic_events(user_id: str, topic_idx: int) -> list[dict]:
    with _conn() as con:
        rows = con.execute(
            "SELECT * FROM events WHERE user_id = ? AND topic_idx = ? ORDER BY created_at ASC",
            (user_id, topic_idx),
        ).fetchall()
    return [dict(r) for r in rows]


# ---------------------------------------------------------------------------
# Tutor history
# ---------------------------------------------------------------------------

def save_tutor_message(user_id: str, topic_idx: int, role: str, content: str):
    with _conn() as con:
        con.execute(
            "INSERT INTO tutor_history (user_id, topic_idx, role, content, created_at) VALUES (?,?,?,?,?)",
            (user_id, topic_idx, role, content, time.time()),
        )


def get_tutor_history(user_id: str, topic_idx: int) -> list[dict]:
    with _conn() as con:
        rows = con.execute(
            "SELECT role, content FROM tutor_history WHERE user_id = ? AND topic_idx = ? ORDER BY created_at ASC",
            (user_id, topic_idx),
        ).fetchall()
    return [dict(r) for r in rows]


# Initialise tables on import
init_db()
