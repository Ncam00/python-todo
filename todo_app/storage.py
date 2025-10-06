"""Storage layer for persisting todos to JSON file."""

import json
from pathlib import Path
from typing import List, Dict, Any
from todo_app.models import Todo


class TodoStorage:
    """Handles persistence of todos to JSON file.

    Attributes:
        data_dir: Directory where todo data is stored
        data_file: Path to the JSON file containing todos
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
        """Create data directory if it doesn't exist."""
        self.data_dir.mkdir(parents=True, exist_ok=True)

    def load(self) -> List[Todo]:
        """Load todos from JSON file.

        Returns:
            List of Todo objects (empty list if file doesn't exist or is invalid)
        """
        if not self.data_file.exists():
            return []

        try:
            data = self._read_json_file()
            return self._deserialize_todos(data)
        except (json.JSONDecodeError, KeyError, ValueError):
            # Handle corrupted or invalid JSON
            return []

    def save(self, todos: List[Todo]) -> None:
        """Save todos to JSON file.

        Args:
            todos: List of Todo objects to save
        """
        self.ensure_data_dir()

        data = self._serialize_todos(todos)
        self._write_json_file(data)
        self._set_file_permissions()

    def get_next_id(self) -> int:
        """Get the next available todo ID.

        Returns:
            Next ID to use for a new todo
        """
        todos = self.load()
        if not todos:
            return 1

        return max(todo.id for todo in todos) + 1

    def _read_json_file(self) -> Dict[str, Any]:
        """Read and parse JSON file.

        Returns:
            Parsed JSON data as dictionary
        """
        with open(self.data_file, "r") as f:
            return json.load(f)

    def _write_json_file(self, data: Dict[str, Any]) -> None:
        """Write data to JSON file with formatting.

        Args:
            data: Dictionary to serialize to JSON
        """
        with open(self.data_file, "w") as f:
            json.dump(data, f, indent=2)

    def _deserialize_todos(self, data: Dict[str, Any]) -> List[Todo]:
        """Convert JSON data to Todo objects.

        Args:
            data: Dictionary containing todos data

        Returns:
            List of Todo objects
        """
        # Validate structure
        if not isinstance(data, dict) or "todos" not in data:
            return []

        # Deserialize each todo
        return [Todo.from_dict(todo_data) for todo_data in data["todos"]]

    def _serialize_todos(self, todos: List[Todo]) -> Dict[str, Any]:
        """Convert Todo objects to JSON-serializable dictionary.

        Args:
            todos: List of Todo objects

        Returns:
            Dictionary ready for JSON serialization
        """
        next_id = self._calculate_next_id(todos)

        return {
            "next_id": next_id,
            "todos": [todo.to_dict() for todo in todos],
        }

    def _calculate_next_id(self, todos: List[Todo]) -> int:
        """Calculate the next available ID based on existing todos.

        Args:
            todos: List of existing todos

        Returns:
            Next ID to use
        """
        if not todos:
            return 1
        return max(todo.id for todo in todos) + 1

    def _set_file_permissions(self) -> None:
        """Set restrictive permissions on data file (owner read/write only)."""
        self.data_file.chmod(0o600)
