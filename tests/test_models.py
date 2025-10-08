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
        pass

    # TODO: Implement this test
    def test_todo_defaults(self):
        """Test Todo default values.

        Hint: Create a Todo with only id and title, verify:
        - completed defaults to False
        - completed_at defaults to None
        - created_at is set automatically
        """
        pass

    # TODO: Implement this test
    def test_reject_empty_title(self):
        """Test that empty title raises ValueError.

        Hint: Use pytest.raises(ValueError) to check that
        creating a Todo with title="" raises an error.
        """
        pass

    # TODO: Implement this test
    def test_reject_whitespace_only_title(self):
        """Test that whitespace-only title raises ValueError.

        Hint: Try creating a Todo with title="   " (spaces only)
        """
        pass

    # TODO: Implement this test
    def test_reject_title_too_long(self):
        """Test that title over 200 chars raises ValueError.

        Hint: Create a string with 201 'a' characters using "a" * 201
        """
        pass

    # TODO: Implement this test
    def test_accept_title_exactly_200_chars(self):
        """Test that exactly 200 char title is accepted.

        Hint: Create a string with exactly 200 characters
        """
        pass

    # TODO: Implement this test
    def test_title_is_stripped(self):
        """Test that title whitespace is stripped.

        Hint: Create a Todo with title="  Test task  "
        and verify the result is "Test task" (no spaces)
        """
        pass

    # TODO: Implement this test
    def test_to_dict_serialization(self):
        """Test Todo serialization to dictionary.

        Hint: Create a Todo, call todo.to_dict(), and verify:
        - All fields are present in the dictionary
        - Datetime objects are converted to ISO format strings
        - None values remain None
        """
        pass

    # TODO: Implement this test
    def test_to_dict_with_completed_at(self):
        """Test serialization when todo is completed.

        Hint: Create a Todo with completed=True and a completed_at datetime,
        verify completed_at is serialized to ISO format string.
        """
        pass

    # TODO: Implement this test
    def test_from_dict_deserialization(self):
        """Test Todo deserialization from dictionary.

        Hint: Create a dictionary with todo data (use ISO format strings
        for datetimes), call Todo.from_dict(data), verify all fields.
        """
        pass

    # TODO: Implement this test
    def test_from_dict_with_completed_at(self):
        """Test deserialization with completed_at timestamp.

        Hint: Include a completed_at ISO string in your test data
        """
        pass

    # TODO: Implement this test
    def test_round_trip_serialization(self):
        """Test that to_dict and from_dict are inverses.

        Hint: Create a Todo, convert to dict with to_dict(),
        then convert back with from_dict(), verify they match.
        """
        pass
