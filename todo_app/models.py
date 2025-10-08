"""Data models for the todo application.

This module defines the Todo class that represents a single todo item.
You'll need to implement validation and serialization methods.
"""

from dataclasses import dataclass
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
    pass  # Replace this with your field definitions

    def __post_init__(self):
        """Validate the todo item after initialization.

        TODO: Implement validation:
        - Title must not be empty (after stripping whitespace)
        - Title must not exceed 200 characters
        - Raise ValueError with descriptive message if validation fails
        """
        pass  # Implement your validation logic here

    def to_dict(self) -> dict:
        """Convert the todo to a dictionary for JSON serialization.

        TODO: Return a dictionary with all fields.
        - Convert datetime objects to ISO format strings using .isoformat()
        - Handle None values appropriately

        Returns:
            dict: Dictionary representation of the todo
        """
        pass  # Implement serialization logic here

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
        pass  # Implement deserialization logic here
