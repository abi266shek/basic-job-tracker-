"""Central settings for Basic Job Tracker."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "jobs.db"
SCHEMA_PATH = ROOT / "sql" / "schema.sql"
STYLE_PATH = ROOT / "assets" / "style.css"

APP_TITLE = "Basic Job Tracker"
STATUSES = ["Pending", "In Progress", "Completed"]
DEFAULT_STATUS = STATUSES[0]
