from datetime import date, datetime
from typing import List, Optional
from src.todo.models import TodoItem, Status
from src.todo.storage import StorageInterface
from dataclasses import replace

class TodoLibrary:
    """Core business logic for the Todo application."""

    def __init__(self, storage: StorageInterface):
        self.storage = storage

    def add_task(self, title: str, description: str = "", due_date: Optional[date] = None) -> TodoItem:
        """Adds a new task to the library."""
        if not title.strip():
            raise ValueError("Task title cannot be empty.")

        item = TodoItem(
            id=0,  # Storage will assign a real ID
            title=title,
            description=description,
            status=Status.TODO,
            due_date=due_date,
            created_at=datetime.now()
        )
        return self.storage.save(item)

    def complete_task(self, task_id: int) -> TodoItem:
        """Marks a task as completed."""
        item = self.storage.get(task_id)
        if not item:
            raise ValueError(f"Task with ID {task_id} not found.")

        updated_item = replace(item, status=Status.DONE)
        return self.storage.save(updated_item)

    def reopen_task(self, task_id: int) -> TodoItem:
        """Marks a completed task as incomplete."""
        item = self.storage.get(task_id)
        if not item:
            raise ValueError(f"Task with ID {task_id} not found.")

        updated_item = replace(item, status=Status.TODO)
        return self.storage.save(updated_item)

    def update_task(self, task_id: int, title: Optional[str] = None,
                    description: Optional[str] = None, due_date: Optional[date] = None) -> TodoItem:
        """Updates an existing task's attributes."""
        item = self.storage.get(task_id)
        if not item:
            raise ValueError(f"Task with ID {task_id} not found.")

        updates = {}
        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty.")
            updates["title"] = title
        if description is not None:
            updates["description"] = description
        if due_date is not None:
            updates["due_date"] = due_date

        if not updates:
            return item

        updated_item = replace(item, **updates)
        return self.storage.save(updated_item)

    def remove_task(self, task_id: int) -> bool:
        """Removes a task from the library."""
        return self.storage.delete(task_id)

    def list_tasks(self, filter_status: Optional[str] = "all") -> List[TodoItem]:
        """Lists tasks filtered by status."""
        status_enum = None
        if filter_status == "todo":
            status_enum = Status.TODO
        elif filter_status == "done":
            status_enum = Status.DONE

        return self.storage.list(status_enum)
