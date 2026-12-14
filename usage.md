# Usage

1. **Create a task** – open "Create a task", fill in the name (required), description, assignee and due date.
2. **Filter** – use the status drop-down above the task table.
3. **Update** – choose a task under "Update or delete a task", change fields, press *Save changes*.
4. **Delete** – choose a task and press *Delete selected task*.

## Optional sample data
```bash
python scripts/seed_sample_data.py
```
Adds three tasks whose names start with "Sample:" so you can try the interface.

## Run the tests
```bash
pip install pytest
python -m pytest
```

## Not implemented
Email / push deadline notifications, user accounts and authentication.
