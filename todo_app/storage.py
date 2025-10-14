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
        self.data_dir.mkdir(parents=True, exist_ok=True)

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
        # Return empty list if file doesn't exist
        if not self.data_file.exists():
            return []

        try:
            # Read and parse JSON file
            with open(self.data_file, "r") as f:
                data = json.load(f)

            # Validate structure
            if not isinstance(data, dict) or "todos" not in data:
                return []

            # Convert dictionaries to Todo objects
            return [Todo.from_dict(todo_data) for todo_data in data["todos"]]

        except (json.JSONDecodeError, KeyError, ValueError):
            # Handle corrupted or invalid files gracefully
            return []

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
        # Ensure directory exists
        self.ensure_data_dir()

        # Calculate next ID
        next_id = max(todo.id for todo in todos) + 1 if todos else 1

        # Create data structure
        data = {
            "next_id": next_id,
            "todos": [todo.to_dict() for todo in todos],
        }

        # Write to JSON file
        with open(self.data_file, "w") as f:
            json.dump(data, f, indent=2)

        # Set file permissions (owner read/write only)
        self.data_file.chmod(0o600)

    def get_next_id(self) -> int:
        """Get the next available todo ID.

        TODO: Implement ID generation:
        1. Load existing todos
        2. If no todos exist, return 1
        3. Otherwise, find the maximum ID and return max_id + 1

        Returns:
            Next ID to use for a new todo
        """
        todos = self.load()
        if not todos:
            return 1
        return max(todo.id for todo in todos) + 1
