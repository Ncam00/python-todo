"""Tests for the TodoStorage class.

This file contains tests for file I/O and data persistence.
Write tests to verify your TodoStorage implementation.

Run tests with: uv run pytest tests/test_storage.py -v
"""

from pathlib import Path
from todo_app.models import Todo
from todo_app.storage import TodoStorage
from datetime import datetime
import json
import pytest


# TODO: Add tests for TodoStorage.ensure_data_dir()
# TODO: Add tests for TodoStorage.load() - empty file, missing file, corrupted JSON
# TODO: Add tests for TodoStorage.save() - creates file, writes JSON correctly
# TODO: Add tests for TodoStorage.get_next_id() - handles empty list, finds max ID
# TODO: Add tests for file permissions (0o600)


class TestTodoStorage:
    """Test cases for TodoStorage."""

    @pytest.fixture
    def temp_storage(self, tmp_path):
        """Create a temporary storage instance for testing.

        Hint: Use tmp_path (provided by pytest) as the data_dir
        """
        return TodoStorage(data_dir=tmp_path)

    # TODO: Write your tests here
    def test_ensure_data_dir_creates_directory(self, temp_storage):
        """Test that ensure_data_dir creates the directory."""
        pass

    def test_load_returns_empty_list_when_file_missing(self, temp_storage):
        """Test loading from non-existent file returns empty list."""
        pass

    def test_save_and_load_todos(self, temp_storage):
        """Test saving and loading todos."""
        pass

    def test_get_next_id_returns_1_for_empty_list(self, temp_storage):
        """Test get_next_id returns 1 when no todos exist."""
        pass

    def test_get_next_id_increments_max_id(self, temp_storage):
        """Test get_next_id returns max_id + 1."""
        pass

    # Add more tests...
