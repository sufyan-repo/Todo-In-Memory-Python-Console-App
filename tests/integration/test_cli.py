import pytest
import sys
import io
from src.todo.storage import InMemoryStorage
from src.todo.core import TodoLibrary
from src.todo import cli

@pytest.fixture
def library():
    return TodoLibrary(InMemoryStorage())

def test_cli_add_and_list(library, monkeypatch):
    """Test adding a task and then listing it via CLI handlers."""
    # Capture stdout
    stdout = io.StringIO()
    monkeypatch.setattr(sys, "stdout", stdout)

    # 1. Add Task
    class ArgsAdd:
        command = "add"
        title = "Buy Milk"
        desc = "Grocery store"
        due = "2025-01-01"

    cli.add_handler(library, ArgsAdd())
    output_add = stdout.getvalue()
    assert "Task added successfully with ID: 1" in output_add

    # Clear buffer
    stdout.truncate(0)
    stdout.seek(0)

    # 2. List Tasks
    class ArgsList:
        command = "list"
        status = "all"

    cli.list_handler(library, ArgsList())
    output_list = stdout.getvalue()
    assert "1" in output_list
    assert "TODO" in output_list
    assert "Buy Milk" in output_list
    assert "2025-01-01" in output_list

def test_cli_done_and_delete(library, monkeypatch):
    """Test marking a task as done and then deleting it."""
    stdout = io.StringIO()
    monkeypatch.setattr(sys, "stdout", stdout)

    # Add task first
    library.add_task("Test Task")

    # 1. Mark Done
    class ArgsDone:
        id = 1
    cli.done_handler(library, ArgsDone())
    assert "Task 1 marked as done" in stdout.getvalue()

    # 2. Verify status via list
    stdout.truncate(0)
    stdout.seek(0)
    class ArgsList:
        status = "done"
    cli.list_handler(library, ArgsList())
    assert "DONE" in stdout.getvalue()

    # 2.5 Mark Undone
    stdout.truncate(0)
    stdout.seek(0)
    class ArgsUndone:
        id = 1
    cli.undone_handler(library, ArgsUndone())
    assert "Task 1 marked as incomplete" in stdout.getvalue()

    # 2.6 Verify status via list
    stdout.truncate(0)
    stdout.seek(0)
    class ArgsListTodo:
        status = "todo"
    cli.list_handler(library, ArgsListTodo())
    assert "TODO" in stdout.getvalue()

    # 3. Delete
    stdout.truncate(0)
    stdout.seek(0)
    class ArgsDelete:
        id = 1
    cli.delete_handler(library, ArgsDelete())
    assert "Task 1 deleted" in stdout.getvalue()

    # 4. Verify gone
    stdout.truncate(0)
    stdout.seek(0)
    cli.list_handler(library, ArgsList())
    assert "No tasks found" in stdout.getvalue()

def test_cli_update(library, monkeypatch):
    """Test updating a task via CLI handler."""
    stdout = io.StringIO()
    monkeypatch.setattr(sys, "stdout", stdout)

    library.add_task("Initial Title")

    class ArgsUpdate:
        id = 1
        title = "Updated Title"
        desc = "Updated Desc"
        due = "2026-01-01"

    cli.update_handler(library, ArgsUpdate())
    assert "Task 1 updated successfully" in stdout.getvalue()

    stdout.truncate(0)
    stdout.seek(0)
    class ArgsList:
        status = "all"
    cli.list_handler(library, ArgsList())
    output = stdout.getvalue()
    assert "Updated Title" in output
    assert "Updated Desc" in output
    assert "2026-01-01" in output
