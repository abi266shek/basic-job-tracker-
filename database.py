"""SQLite data-access layer for the task tracker."""
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
import sqlite3

from config import settings


@contextmanager
def connect(db_path=None):
    path = Path(db_path or settings.DB_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def initialize(db_path=None):
    schema = settings.SCHEMA_PATH.read_text(encoding="utf-8")
    with connect(db_path) as conn:
        conn.executescript(schema)


def create_task(title, description, assignee, due_date, db_path=None):
    with connect(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO tasks (title, description, assignee, due_date, status, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (title, description, assignee, due_date, settings.DEFAULT_STATUS,
             datetime.now().isoformat(timespec="seconds")),
        )
        return cur.lastrowid


def get_tasks(db_path=None):
    with connect(db_path) as conn:
        return conn.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()


def update_task(task_id, title, description, assignee, due_date, status, db_path=None):
    if status not in settings.STATUSES:
        raise ValueError(f"Unknown status: {status!r}")
    with connect(db_path) as conn:
        conn.execute(
            "UPDATE tasks SET title=?, description=?, assignee=?, due_date=?, status=? WHERE id=?",
            (title, description, assignee, due_date, status, task_id),
        )


def delete_task(task_id, db_path=None):
    with connect(db_path) as conn:
        conn.execute("DELETE FROM tasks WHERE id=?", (task_id,))
