"""Insert a few clearly-labelled sample tasks so the UI has something to show.

Usage (from the repository root):  python scripts/seed_sample_data.py
"""
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src import database  # noqa: E402

SAMPLES = [
    ("Sample: Prepare weekly report", "Collect updates from the team.", "Asha", 2),
    ("Sample: Review pull requests", "Check open pull requests.", "Ravi", 4),
    ("Sample: Update documentation", "Refresh the README screenshots.", "Meena", 7),
]

if __name__ == "__main__":
    database.initialize()
    for title, desc, who, days in SAMPLES:
        database.create_task(title, desc, who, (date.today() + timedelta(days=days)).isoformat())
    print(f"Inserted {len(SAMPLES)} sample tasks.")
