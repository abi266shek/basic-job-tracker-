from pathlib import Path
import sqlite3
from datetime import datetime

DB_PATH = Path(__file__).resolve().parent / "data" / "jobs.db"

def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def initialize():
    with connect() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT DEFAULT '',
                assignee TEXT DEFAULT '',
                due_date TEXT DEFAULT '',
                status TEXT NOT NULL DEFAULT 'Pending',
                created_at TEXT NOT NULL
            )
        ''')

def create_task(title, description, assignee, due_date):
    with connect() as conn:
        conn.execute(
            "INSERT INTO tasks (title, description, assignee, due_date, status, created_at) VALUES (?, ?, ?, ?, 'Pending', ?)",
            (title, description, assignee, due_date, datetime.now().isoformat(timespec="seconds"))
        )

def get_tasks():
    with connect() as conn:
        return conn.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()

def update_task(task_id, title, description, assignee, due_date, status):
    with connect() as conn:
        conn.execute(
            "UPDATE tasks SET title=?, description=?, assignee=?, due_date=?, status=? WHERE id=?",
            (title, description, assignee, due_date, status, task_id)
        )

def delete_task(task_id):
    with connect() as conn:
        conn.execute("DELETE FROM tasks WHERE id=?", (task_id,))
