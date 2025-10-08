"""Tests for the commands module.

This file contains tests for the business logic functions.
Write tests to verify each command function works correctly.

Run tests with: uv run pytest tests/test_commands.py -v
"""

from datetime import datetime
from todo_app import commands
from todo_app.models import Todo
from todo_app.storage import TodoStorage
import pytest


class TestCommands:
    """Test cases for command functions."""

    @pytest.fixture
    def temp_storage(self, tmp_path):
        """Create a temporary storage instance for testing."""
        return TodoStorage(data_dir=tmp_path)

    # TODO: Write tests for create_todo()
    def test_create_todo(self, temp_storage):
        """Test creating a new todo."""
        pass

    def test_create_todo_with_invalid_title(self, temp_storage):
        """Test creating todo with empty title raises error."""
        pass

    # TODO: Write tests for list_todos()
    def test_list_todos_returns_all_todos(self, temp_storage):
        """Test listing all todos."""
        pass

    def test_list_todos_filter_pending(self, temp_storage):
        """Test filtering for pending todos only."""
        pass

    def test_list_todos_filter_completed(self, temp_storage):
        """Test filtering for completed todos only."""
        pass

    # TODO: Write tests for complete_todo()
    def test_complete_todo(self, temp_storage):
        """Test marking a todo as completed."""
        pass

    def test_complete_todo_not_found(self, temp_storage):
        """Test completing non-existent todo raises error."""
        pass

    # TODO: Write tests for delete_todo()
    def test_delete_todo(self, temp_storage):
        """Test deleting a todo."""
        pass

    def test_delete_todo_not_found(self, temp_storage):
        """Test deleting non-existent todo raises error."""
        pass

    # TODO: Write tests for show_todo()
    def test_show_todo(self, temp_storage):
        """Test showing a specific todo."""
        pass

    def test_show_todo_not_found(self, temp_storage):
        """Test showing non-existent todo raises error."""
        pass

    # TODO: Write tests for clear_completed()
    def test_clear_completed(self, temp_storage):
        """Test clearing all completed todos."""
        pass

    def test_clear_completed_when_none_completed(self, temp_storage):
        """Test clearing when no todos are completed."""
        pass

    # Add more tests...
