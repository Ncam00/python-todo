"""Storage layer for persisting todos to JSON file.

This module handles reading and writing todos to a JSON file.
"""

import json
from pathlib import Path
from typing import List
from todo_app.models import Todo


class TodoStorage:
    """Handles persistence of todos to JSON file.

    The storage file will be located at ~/.todo-app/todos.json
    """

    def __init__(self, data_dir: Path = None):
        """Initialize TodoStorage.

        Args:
            data_dir: Directory for storage (defaults to ~/.todo-app)
        """
        if data_dir is None:
            data_dir = Path.home() / ".todo-app"
        self.data_dir = Path(data_dir)
        self.data_file = self.data_dir / "todos.json"

    def ensure_data_dir(self) -> None:
        """Create data directory if it doesn't exist.

        TODO: Use Path.mkdir() with parents=True and exist_ok=True
        """
        pass  # Implement directory creation

    def load(self) -> List[Todo]:
        """Load todos from JSON file.

        TODO: Implement loading logic:
        1. Check if data_file exists (return empty list if not)
        2. Open and read the JSON file
        3. Parse JSON and convert to Todo objects using Todo.from_dict()
        4. Handle errors gracefully (JSONDecodeError, KeyError, ValueError)
        5. Return empty list on any error

        Returns:
            List of Todo objects (empty list if file doesn't exist or is invalid)
        """
        pass  # Implement loading logic

    def save(self, todos: List[Todo]) -> None:
        """Save todos to JSON file.

        TODO: Implement saving logic:
        1. Ensure data directory exists
        2. Convert todos to dictionaries using todo.to_dict()
        3. Create data structure: {"next_id": <next_id>, "todos": [<todo_dicts>]}
        4. Write to JSON file with indent=2 for readability
        5. Set file permissions to 0o600 (owner read/write only)

        Args:
            todos: List of Todo objects to save
        """
        pass  # Implement saving logic

    def get_next_id(self) -> int:
        """Get the next available todo ID.

        TODO: Implement ID generation:
        1. Load existing todos
        2. If no todos exist, return 1
        3. Otherwise, find the maximum ID and return max_id + 1

        Returns:
            Next ID to use for a new todo
        """
        pass  # Implement ID generation logic
