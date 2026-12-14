import pytest

from src import database


@pytest.fixture()
def db(tmp_path):
    path = tmp_path / "test.db"
    database.initialize(path)
    return path


def test_create_and_list(db):
    task_id = database.create_task("Write report", "desc", "Asha", "2026-12-20", db_path=db)
    tasks = database.get_tasks(db_path=db)
    assert len(tasks) == 1
    assert tasks[0]["id"] == task_id
    assert tasks[0]["status"] == "Pending"


def test_update_status(db):
    task_id = database.create_task("A", "", "", "2026-12-20", db_path=db)
    database.update_task(task_id, "A", "", "", "2026-12-21", "Completed", db_path=db)
    assert database.get_tasks(db_path=db)[0]["status"] == "Completed"


def test_invalid_status_rejected(db):
    task_id = database.create_task("A", "", "", "2026-12-20", db_path=db)
    with pytest.raises(ValueError):
        database.update_task(task_id, "A", "", "", "2026-12-21", "Done-ish", db_path=db)


def test_delete(db):
    task_id = database.create_task("A", "", "", "2026-12-20", db_path=db)
    database.delete_task(task_id, db_path=db)
    assert database.get_tasks(db_path=db) == []
