import pytest
from datetime import date
from src.todo.models import Status
from src.todo.storage import InMemoryStorage
from src.todo.core import TodoLibrary

@pytest.fixture
def storage():
    return InMemoryStorage()

@pytest.fixture
def library(storage):
    return TodoLibrary(storage)

def test_add_task(library):
    item = library.add_task("Test Title", "Test Desc", date(2025, 1, 1))
    assert item.id == 1
    assert item.title == "Test Title"
    assert item.status == Status.TODO

def test_add_task_empty_title(library):
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        library.add_task("")

def test_complete_task(library):
    library.add_task("Finish Code")
    item = library.complete_task(1)
    assert item.status == Status.DONE

def test_reopen_task(library):
    library.add_task("Reopen me")
    library.complete_task(1)
    item = library.reopen_task(1)
    assert item.status == Status.TODO

def test_update_task(library):
    library.add_task("Old Title", "Old Desc", date(2025, 1, 1))
    item = library.update_task(1, title="New Title", description="New Desc", due_date=date(2026, 1, 1))
    assert item.title == "New Title"
    assert item.description == "New Desc"
    assert item.due_date == date(2026, 1, 1)

def test_update_task_partial(library):
    library.add_task("Title")
    item = library.update_task(1, title="Updated")
    assert item.title == "Updated"
    assert item.description == ""  # Stays the same

def test_complete_non_existent_task(library):
    with pytest.raises(ValueError, match="Task with ID 999 not found"):
        library.complete_task(999)

def test_remove_task(library):
    library.add_task("Temporary Task")
    assert library.remove_task(1) is True
    assert len(library.list_tasks()) == 0

def test_list_tasks_filtering(library):
    library.add_task("Task 1")
    library.add_task("Task 2")
    library.complete_task(1)

    assert len(library.list_tasks("all")) == 2
    assert len(library.list_tasks("todo")) == 1
    assert len(library.list_tasks("done")) == 1
