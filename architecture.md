# Architecture

| Layer | File | Responsibility |
|-------|------|----------------|
| UI | `app.py` | Streamlit page: metrics, create form, task table, edit/delete |
| Data access | `src/database.py` | SQLite create / read / update / delete functions |
| Schema | `sql/schema.sql` | `tasks` table definition |
| Settings | `config/settings.py` | Paths, status list, app title |
| Styling | `assets/style.css` | Small CSS tweaks loaded by the UI |

The UI never writes SQL; it calls functions in `src/database.py`. The database file
`data/jobs.db` is created automatically on first run and is git-ignored.
