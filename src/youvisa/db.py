import os
import sqlite3
from datetime import datetime, timezone

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "youvisa.db")


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def get_conn() -> sqlite3.Connection:
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_conn()
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS processes (
            process_id TEXT PRIMARY KEY,
            status TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            process_id TEXT NOT NULL,
            from_status TEXT NOT NULL,
            to_status TEXT NOT NULL,
            event TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            process_id TEXT NOT NULL,
            channel TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )

    conn.commit()
    conn.close()


def create_process(process_id: str, status: str) -> None:
    conn = get_conn()
    conn.execute(
        "INSERT INTO processes(process_id, status, updated_at) VALUES(?, ?, ?)",
        (process_id, status, _utc_now()),
    )
    conn.commit()
    conn.close()


def get_process(process_id: str):
    conn = get_conn()
    cur = conn.execute(
        "SELECT process_id, status, updated_at FROM processes WHERE process_id = ?",
        (process_id,),
    )
    row = cur.fetchone()
    conn.close()
    return row


def update_status(process_id: str, from_status: str, to_status: str, event: str) -> None:
    conn = get_conn()
    conn.execute(
        "UPDATE processes SET status = ?, updated_at = ? WHERE process_id = ?",
        (to_status, _utc_now(), process_id),
    )
    conn.execute(
        "INSERT INTO history(process_id, from_status, to_status, event, created_at) VALUES(?, ?, ?, ?, ?)",
        (process_id, from_status, to_status, event, _utc_now()),
    )
    conn.commit()
    conn.close()


def list_history(process_id: str):
    conn = get_conn()
    cur = conn.execute(
        "SELECT process_id, from_status, to_status, event, created_at FROM history WHERE process_id = ? ORDER BY id",
        (process_id,),
    )
    rows = cur.fetchall()
    conn.close()
    return rows


def add_notification(process_id: str, channel: str, message: str) -> None:
    conn = get_conn()
    conn.execute(
        "INSERT INTO notifications(process_id, channel, message, created_at) VALUES(?, ?, ?, ?)",
        (process_id, channel, message, _utc_now()),
    )
    conn.commit()
    conn.close()
