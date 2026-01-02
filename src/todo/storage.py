from abc import ABC, abstractmethod
from typing import List, Optional
from src.todo.models import TodoItem, Status

class StorageInterface(ABC):
    """Abstract base class for todo storage implementations."""

    @abstractmethod
    def save(self, item: TodoItem) -> TodoItem:
        """Saves a todo item and returns the saved instance with an assigned ID."""
        pass

    @abstractmethod
    def get(self, item_id: int) -> Optional[TodoItem]:
        """Retrieves a todo item by its ID."""
        pass

    @abstractmethod
    def list(self, status: Optional[Status] = None) -> List[TodoItem]:
        """Returns a list of all todo items, optionally filtered by status."""
        pass

    @abstractmethod
    def delete(self, item_id: int) -> bool:
        """Deletes a todo item by its ID. Returns True if successful."""
        pass

class InMemoryStorage(StorageInterface):
    """In-memory implementation of the StorageInterface."""

    def __init__(self):
        self._items = {}
        self._next_id = 1

    def save(self, item: TodoItem) -> TodoItem:
        # If item has no ID (represented by 0 or None for new items)
        # However, dataclass is frozen, so we must create a new one
        if item.id == 0:
            assigned_id = self._next_id
            self._next_id += 1
            from dataclasses import replace
            new_item = replace(item, id=assigned_id)
            self._items[assigned_id] = new_item
            return new_item
        else:
            self._items[item.id] = item
            return item

    def get(self, item_id: int) -> Optional[TodoItem]:
        return self._items.get(item_id)

    def list(self, status: Optional[Status] = None) -> List[TodoItem]:
        all_items = list(self._items.values())
        if status:
            return [item for item in all_items if item.status == status]
        return all_items

    def delete(self, item_id: int) -> bool:
        if item_id in self._items:
            del self._items[item_id]
            return True
        return False
