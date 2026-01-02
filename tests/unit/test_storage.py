import pytest
from datetime import date, datetime
from src.todo.models import TodoItem, Status
from src.todo.storage import InMemoryStorage

@pytest.fixture
def storage():
    return InMemoryStorage()

def test_storage_save_and_get(storage):
    item = TodoItem(0, "Title", "", Status.TODO, None, datetime.now())
    saved = storage.save(item)

    assert saved.id == 1
    assert storage.get(1).title == "Title"

def test_storage_list(storage):
    storage.save(TodoItem(0, "T1", "", Status.TODO, None, datetime.now()))
    storage.save(TodoItem(0, "T2", "", Status.DONE, None, datetime.now()))

    assert len(storage.list()) == 2
    assert len(storage.list(Status.DONE)) == 1

def test_storage_delete(storage):
    storage.save(TodoItem(0, "T1", "", Status.TODO, None, datetime.now()))
    assert storage.delete(1) is True
    assert storage.get(1) is None
    assert storage.delete(999) is False
