# Basic Job Tracker

A reconstructed task-tracking web application based on the supplied *Basic Job Tracker* presentation.

## Features implemented
- Create tasks with a title, description, due date, assignee, and status
- View and filter tasks
- Update task status and edit task details
- Delete tasks
- Summary counts for total, pending, in-progress, and completed tasks
- SQLite storage (local database file created automatically)

## Technology choice
The presentation describes a web interface, Python or Node.js backend, and a relational database. This reconstruction uses **Python + Streamlit + SQLite** to provide a simple, runnable implementation without requiring a separate database server.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
streamlit run app.py
```
Open the local URL printed by Streamlit (usually http://localhost:8501).

## Repository structure
```text
basic-job-tracker/
├── app.py                 # Streamlit user interface
├── assets/                # CSS used by the UI
├── config/                # Settings (paths, statuses)
├── data/                  # SQLite database is generated here at runtime
├── docs/                  # Architecture and usage notes
├── scripts/               # Optional sample-data seeding script
├── sql/                   # Database schema
├── src/                   # Database access code
├── tests/                 # Unit tests (pytest)
├── requirements.txt
├── pytest.ini
├── LICENSE
└── README.md
```

## Tests
```bash
pip install pytest
python -m pytest
```

## Notes
This is a reconstructed implementation, not the original project source code. The supplied presentation mentions task assignment, progress tracking, reporting, and deadline notifications. This version includes task assignment and status tracking; automatic email/push notifications and multi-user authentication are not implemented.

## License
MIT — see [LICENSE](LICENSE).
