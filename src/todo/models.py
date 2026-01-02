from enum import Enum
from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional

class Status(Enum):
    """Represents the status of a todo item."""
    TODO = "todo"
    DONE = "done"

@dataclass(frozen=True)
class TodoItem:
    """Represents a single task in the todo application."""
    id: int
    title: str
    description: str
    status: Status
    due_date: Optional[date]
    created_at: datetime
