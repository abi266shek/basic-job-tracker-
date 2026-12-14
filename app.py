import streamlit as st
import pandas as pd
from datetime import date
from config import settings
from src import database

st.set_page_config(page_title=settings.APP_TITLE, page_icon="📋", layout="wide")
database.initialize()
if settings.STYLE_PATH.exists():
    st.markdown(f"<style>{settings.STYLE_PATH.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

st.title("📋 Basic Job Tracker")
st.caption("Create, assign, organize, and track tasks in one place.")

tasks = database.get_tasks()
df = pd.DataFrame([dict(row) for row in tasks]) if tasks else pd.DataFrame(
    columns=["id", "title", "description", "assignee", "due_date", "status", "created_at"]
)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total tasks", len(df))
c2.metric("Pending", int((df.status == "Pending").sum()) if not df.empty else 0)
c3.metric("In progress", int((df.status == "In Progress").sum()) if not df.empty else 0)
c4.metric("Completed", int((df.status == "Completed").sum()) if not df.empty else 0)

with st.expander("➕ Create a task", expanded=not bool(len(df))):
    with st.form("create_task_form", clear_on_submit=True):
        title = st.text_input("Task name *")
        description = st.text_area("Description")
        assignee = st.text_input("Assigned to")
        due_date = st.date_input("Due date", value=date.today())
        submitted = st.form_submit_button("Add task", type="primary")
        if submitted:
            if not title.strip():
                st.error("Please enter a task name.")
            else:
                database.create_task(title.strip(), description.strip(), assignee.strip(), due_date.isoformat())
                st.success("Task created.")
                st.rerun()

st.subheader("Task list")
status_filter = st.selectbox("Filter by status", ["All", *settings.STATUSES])
shown = df if status_filter == "All" else df[df.status == status_filter]
if shown.empty:
    st.info("No tasks to display. Create your first task above.")
else:
    display = shown[["id", "title", "assignee", "due_date", "status"]].rename(
        columns={"id": "ID", "title": "Task", "assignee": "Assigned to", "due_date": "Due date", "status": "Status"}
    )
    st.dataframe(display, hide_index=True)

    st.subheader("Update or delete a task")
    task_options = {f"#{row.id} — {row.title}": int(row.id) for row in shown.itertuples()}
    selected_label = st.selectbox("Choose task", list(task_options))
    selected_id = task_options[selected_label]
    current = next(row for row in tasks if row["id"] == selected_id)
    with st.form("edit_task_form"):
        new_title = st.text_input("Task name", value=current["title"])
        new_description = st.text_area("Description", value=current["description"] or "")
        new_assignee = st.text_input("Assigned to", value=current["assignee"] or "")
        parsed_due = date.fromisoformat(current["due_date"]) if current["due_date"] else date.today()
        new_due = st.date_input("Due date", value=parsed_due)
        statuses = settings.STATUSES
        new_status = st.selectbox("Status", statuses, index=statuses.index(current["status"]))
        save = st.form_submit_button("Save changes", type="primary")
        if save:
            if not new_title.strip():
                st.error("Task name cannot be empty.")
            else:
                database.update_task(selected_id, new_title.strip(), new_description.strip(),
                                     new_assignee.strip(), new_due.isoformat(), new_status)
                st.success("Task updated.")
                st.rerun()
    if st.button("Delete selected task", type="secondary"):
        database.delete_task(selected_id)
        st.success("Task deleted.")
        st.rerun()

st.caption("Local prototype: task data is stored in data/jobs.db on this computer.")
