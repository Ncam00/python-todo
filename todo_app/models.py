"""Data models for the todo application."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Todo:
    """Represents a single todo item.

    Attributes:
        id: Unique identifier for the todo
        title: Description of the todo task (max 200 chars)
        completed: Whether the todo is completed
        created_at: When the todo was created
        completed_at: When the todo was completed (None if not completed)
    """

    id: int
    title: str
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None

    def __post_init__(self) -> None:
        """Validate and normalize todo data after initialization."""
        self._normalize_title()
        self._validate_title()

    def _normalize_title(self) -> None:
        """Strip whitespace from title."""
        self.title = self.title.strip()

    def _validate_title(self) -> None:
        """Validate title meets requirements.

        Raises:
            ValueError: If title is empty or exceeds 200 characters
        """
        if not self.title:
            raise ValueError("Title cannot be empty")

        if len(self.title) > 200:
            raise ValueError("Title must be 200 characters or less")

    def to_dict(self) -> dict:
        """Convert Todo to dictionary for JSON serialization.

        Returns:
            Dictionary representation with ISO format timestamps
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
        """Create Todo from dictionary (deserialization).

        Args:
            data: Dictionary with todo data

        Returns:
            Todo instance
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
