"""Tests for the Todo model."""

from datetime import datetime
import pytest
from todo_app.models import Todo


class TestTodoModel:
    """Test cases for the Todo dataclass."""

    def test_create_todo_with_valid_data(self):
        """Test creating a Todo with valid data."""
        todo = Todo(
            id=1,
            title="Buy groceries",
            completed=False,
            created_at=datetime.now()
        )
        assert todo.id == 1
        assert todo.title == "Buy groceries"
        assert todo.completed is False
        assert todo.completed_at is None
        assert isinstance(todo.created_at, datetime)

    def test_todo_defaults(self):
        """Test Todo default values."""
        todo = Todo(id=1, title="Test task")
        assert todo.completed is False
        assert todo.completed_at is None
        assert isinstance(todo.created_at, datetime)

    def test_reject_empty_title(self):
        """Test that empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Todo(id=1, title="")

    def test_reject_whitespace_only_title(self):
        """Test that whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Todo(id=1, title="   ")

    def test_reject_title_too_long(self):
        """Test that title over 200 chars raises ValueError."""
        long_title = "a" * 201
        with pytest.raises(ValueError, match="Title must be 200 characters or less"):
            Todo(id=1, title=long_title)

    def test_accept_title_exactly_200_chars(self):
        """Test that exactly 200 char title is accepted."""
        title_200 = "a" * 200
        todo = Todo(id=1, title=title_200)
        assert len(todo.title) == 200

    def test_title_is_stripped(self):
        """Test that title whitespace is stripped."""
        todo = Todo(id=1, title="  Test task  ")
        assert todo.title == "Test task"

    def test_to_dict_serialization(self):
        """Test Todo serialization to dictionary."""
        created = datetime(2025, 10, 6, 10, 30, 0)
        todo = Todo(
            id=1,
            title="Test task",
            completed=False,
            created_at=created
        )
        result = todo.to_dict()

        assert result["id"] == 1
        assert result["title"] == "Test task"
        assert result["completed"] is False
        assert result["created_at"] == "2025-10-06T10:30:00"
        assert result["completed_at"] is None

    def test_to_dict_with_completed_at(self):
        """Test serialization when todo is completed."""
        created = datetime(2025, 10, 6, 10, 30, 0)
        completed = datetime(2025, 10, 6, 11, 0, 0)
        todo = Todo(
            id=1,
            title="Test task",
            completed=True,
            created_at=created,
            completed_at=completed
        )
        result = todo.to_dict()

        assert result["completed"] is True
        assert result["completed_at"] == "2025-10-06T11:00:00"

    def test_from_dict_deserialization(self):
        """Test Todo deserialization from dictionary."""
        data = {
            "id": 1,
            "title": "Test task",
            "completed": False,
            "created_at": "2025-10-06T10:30:00",
            "completed_at": None
        }
        todo = Todo.from_dict(data)

        assert todo.id == 1
        assert todo.title == "Test task"
        assert todo.completed is False
        assert todo.created_at == datetime(2025, 10, 6, 10, 30, 0)
        assert todo.completed_at is None

    def test_from_dict_with_completed_at(self):
        """Test deserialization with completed_at timestamp."""
        data = {
            "id": 1,
            "title": "Test task",
            "completed": True,
            "created_at": "2025-10-06T10:30:00",
            "completed_at": "2025-10-06T11:00:00"
        }
        todo = Todo.from_dict(data)

        assert todo.completed is True
        assert todo.completed_at == datetime(2025, 10, 6, 11, 0, 0)

    def test_round_trip_serialization(self):
        """Test that to_dict and from_dict are inverses."""
        original = Todo(
            id=42,
            title="Round trip test",
            completed=True,
            created_at=datetime(2025, 10, 6, 12, 0, 0),
            completed_at=datetime(2025, 10, 6, 13, 0, 0)
        )

        # Serialize and deserialize
        dict_form = original.to_dict()
        restored = Todo.from_dict(dict_form)

        # Compare all fields
        assert restored.id == original.id
        assert restored.title == original.title
        assert restored.completed == original.completed
        assert restored.created_at == original.created_at
        assert restored.completed_at == original.completed_at
