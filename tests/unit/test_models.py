import pytest
from datetime import date, datetime
from src.todo.models import TodoItem, Status

def test_todo_item_creation():
    """Verify that a TodoItem can be correctly instantiated."""
    now = datetime.now()
    due = date(2025, 1, 1)
    item = TodoItem(
        id=1,
        title="Test Task",
        description="Test Description",
        status=Status.TODO,
        due_date=due,
        created_at=now
    )

    assert item.id == 1
    assert item.title == "Test Task"
    assert item.description == "Test Description"
    assert item.status == Status.TODO
    assert item.due_date == due
    assert item.created_at == now

def test_todo_item_immutability():
    """Verify that TodoItem is frozen (immutable)."""
    item = TodoItem(
        id=1,
        title="Test Task",
        description="Test Description",
        status=Status.TODO,
        due_date=None,
        created_at=datetime.now()
    )

    with pytest.raises(AttributeError):
        item.title = "New Title"
