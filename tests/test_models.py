"""Tests for the Todo model.

This file contains tests for the Todo class in todo_app/models.py.
Write tests here to verify your Todo implementation works correctly.

Run tests with: uv run pytest tests/test_models.py -v
"""

from datetime import datetime
from todo_app.models import Todo
import pytest


class TestTodoModel:
    """Test cases for the Todo dataclass."""

    # TODO: Implement this test
    def test_create_todo_with_valid_data(self):
        """Test creating a Todo with valid data.

        Hint: Create a Todo with id=1, title="Buy groceries",
        and verify all fields are set correctly.
        """
        todo = Todo(id=1, title="Buy groceries")
        
        assert todo.id == 1
        assert todo.title == "Buy groceries"
        assert todo.completed == False
        assert todo.completed_at is None
        assert isinstance(todo.created_at, datetime)

    # TODO: Implement this test
    def test_todo_defaults(self):
        """Test Todo default values.

        Hint: Create a Todo with only id and title, verify:
        - completed defaults to False
        - completed_at defaults to None
        - created_at is set automatically
        """
        todo = Todo(id=1, title="Test todo")
        
        assert todo.completed == False
        assert todo.completed_at is None
        assert isinstance(todo.created_at, datetime)
        assert todo.created_at <= datetime.now()

    # TODO: Implement this test
    def test_reject_empty_title(self):
        """Test that empty title raises ValueError.

        Hint: Use pytest.raises(ValueError) to check that
        creating a Todo with title="" raises an error.
        """
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Todo(id=1, title="")

    # TODO: Implement this test
    def test_reject_whitespace_only_title(self):
        """Test that whitespace-only title raises ValueError.

        Hint: Try creating a Todo with title="   " (spaces only)
        and verify it raises ValueError.
        """
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Todo(id=1, title="   ")

    # TODO: Implement this test
    def test_reject_title_too_long(self):
        """Test that title over 200 chars raises ValueError.

        Hint: Create a string with 201 'a' characters using "a" * 201
        """
        long_title = "a" * 201
        with pytest.raises(ValueError, match="Title must be 200 characters or less"):
            Todo(id=1, title=long_title)

    # TODO: Implement this test
    def test_accept_title_exactly_200_chars(self):
        """Test that exactly 200 char title is accepted.

        Hint: Create a string with exactly 200 characters
        """
        title_200_chars = "a" * 200
        todo = Todo(id=1, title=title_200_chars)
        assert todo.title == title_200_chars

    # TODO: Implement this test
    def test_title_is_stripped(self):
        """Test that title whitespace is stripped.

        Hint: Create a Todo with title="  Test task  "
        and verify the result is "Test task" (no spaces)
        """
        todo = Todo(id=1, title="  Test task  ")
        assert todo.title == "Test task"

    # TODO: Implement this test
    def test_to_dict_serialization(self):
        """Test Todo serialization to dictionary.

        Hint: Create a Todo, call todo.to_dict(), and verify:
        - All fields are present in the dictionary
        - Datetime objects are converted to ISO format strings
        - None values remain None
        """
        now = datetime.now()
        todo = Todo(id=1, title="Test task", created_at=now)
        result = todo.to_dict()
        
        assert result["id"] == 1
        assert result["title"] == "Test task"
        assert result["completed"] == False
        assert result["created_at"] == now.isoformat()
        assert result["completed_at"] is None

    # TODO: Implement this test
    def test_to_dict_with_completed_at(self):
        """Test serialization when todo is completed.

        Hint: Create a Todo with completed=True and a completed_at datetime,
        verify completed_at is serialized to ISO format string.
        """
        now = datetime.now()
        completed_time = datetime.now()
        todo = Todo(id=1, title="Test task", completed=True, 
                   created_at=now, completed_at=completed_time)
        result = todo.to_dict()
        
        assert result["completed"] == True
        assert result["completed_at"] == completed_time.isoformat()

    # TODO: Implement this test
    def test_from_dict_deserialization(self):
        """Test Todo deserialization from dictionary.

        Hint: Create a dictionary with todo data (use ISO format strings
        for datetimes), call Todo.from_dict(data), verify all fields.
        """
        now = datetime.now()
        data = {
            "id": 1,
            "title": "Test task",
            "completed": False,
            "created_at": now.isoformat(),
            "completed_at": None
        }
        
        todo = Todo.from_dict(data)
        assert todo.id == 1
        assert todo.title == "Test task"
        assert todo.completed == False
        assert todo.created_at == now
        assert todo.completed_at is None

    # TODO: Implement this test
    def test_from_dict_with_completed_at(self):
        """Test deserialization with completed_at timestamp.

        Hint: Include a completed_at ISO string in your test data
        """
        now = datetime.now()
        completed_time = datetime.now()
        data = {
            "id": 1,
            "title": "Test task",
            "completed": True,
            "created_at": now.isoformat(),
            "completed_at": completed_time.isoformat()
        }
        
        todo = Todo.from_dict(data)
        assert todo.id == 1
        assert todo.title == "Test task"
        assert todo.completed == True
        assert todo.created_at == now
        assert todo.completed_at == completed_time

    # TODO: Implement this test
    def test_round_trip_serialization(self):
        """Test that to_dict and from_dict are inverses.

        Hint: Create a Todo, convert to dict with to_dict(),
        then convert back with from_dict(), verify they match.
        """
        now = datetime.now()
        completed_time = datetime.now()
        original_todo = Todo(id=1, title="Test task", completed=True,
                           created_at=now, completed_at=completed_time)
        
        # Serialize to dict
        data = original_todo.to_dict()
        
        # Deserialize back to Todo
        restored_todo = Todo.from_dict(data)
        
        # Verify they match
        assert restored_todo.id == original_todo.id
        assert restored_todo.title == original_todo.title
        assert restored_todo.completed == original_todo.completed
        assert restored_todo.created_at == original_todo.created_at
        assert restored_todo.completed_at == original_todo.completed_at
