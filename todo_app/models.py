"""Data models for the todo application.

This module defines the Todo class that represents a single todo item.
You'll need to implement validation and serialization methods.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Todo:
    """Represents a single todo item.

    TODO: Add these fields:
    - id: int - Unique identifier for the todo
    - title: str - Description of the task
    - completed: bool - Whether the task is done (default: False)
    - created_at: datetime - When the todo was created
    - completed_at: Optional[datetime] - When the todo was completed (default: None)
    """
    id: int
    title: str
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None

    def __post_init__(self):
        """Validate the todo item after initialization.

        TODO: Implement validation:
        - Title must not be empty (after stripping whitespace)
        - Title must not exceed 200 characters
        - Raise ValueError with descriptive message if validation fails
        """
        # Strip whitespace from title
        self.title = self.title.strip()

        # Validate title is not empty
        if not self.title:
            raise ValueError("Title cannot be empty")

        # Validate title is not too long
        if len(self.title) > 200:
            raise ValueError("Title must be 200 characters or less")

    def to_dict(self) -> dict:
        """Convert the todo to a dictionary for JSON serialization.

        TODO: Return a dictionary with all fields.
        - Convert datetime objects to ISO format strings using .isoformat()
        - Handle None values appropriately

        Returns:
            dict: Dictionary representation of the todo
        """
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed,
            "created_at": self.created_at.isoformat(),
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Todo":
        """Create a Todo instance from a dictionary.

        TODO: Create and return a Todo object from dictionary data.
        - Convert ISO format strings back to datetime objects using datetime.fromisoformat()
        - Handle None values for completed_at

        Args:
            data: Dictionary containing todo data

        Returns:
            Todo: A new Todo instance
        """
        return cls(
            id=data["id"],
            title=data["title"],
            completed=data["completed"],
            created_at=datetime.fromisoformat(data["created_at"]),
            completed_at=(
                datetime.fromisoformat(data["completed_at"])
                if data["completed_at"]
                else None
            ),
        )
