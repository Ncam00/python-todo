"""Tests for the TodoStorage class."""

import json
from pathlib import Path
from datetime import datetime
import pytest
from todo_app.models import Todo
from todo_app.storage import TodoStorage


@pytest.fixture
def temp_storage_dir(tmp_path):
    """Create a temporary storage directory for testing."""
    storage_dir = tmp_path / ".todo-app"
    return storage_dir


@pytest.fixture
def storage(temp_storage_dir):
    """Create a TodoStorage instance with temporary directory."""
    return TodoStorage(data_dir=temp_storage_dir)


class TestTodoStorage:
    """Test cases for TodoStorage class."""

    def test_ensure_data_dir_creates_directory(self, temp_storage_dir):
        """Test that ensure_data_dir creates the data directory."""
        storage = TodoStorage(data_dir=temp_storage_dir)
        assert not temp_storage_dir.exists()

        storage.ensure_data_dir()

        assert temp_storage_dir.exists()
        assert temp_storage_dir.is_dir()

    def test_ensure_data_dir_with_existing_directory(self, temp_storage_dir):
        """Test that ensure_data_dir handles existing directory."""
        temp_storage_dir.mkdir(parents=True)
        storage = TodoStorage(data_dir=temp_storage_dir)

        # Should not raise error
        storage.ensure_data_dir()
        assert temp_storage_dir.exists()

    def test_load_with_no_file_returns_empty_list(self, storage):
        """Test that load returns empty list when file doesn't exist."""
        todos = storage.load()
        assert todos == []

    def test_save_creates_file_and_writes_todos(self, storage, temp_storage_dir):
        """Test that save creates file and writes todos."""
        todos = [
            Todo(id=1, title="Task 1", created_at=datetime(2025, 10, 6, 10, 0, 0)),
            Todo(id=2, title="Task 2", completed=True, created_at=datetime(2025, 10, 6, 11, 0, 0)),
        ]

        storage.save(todos)

        # Verify file was created
        data_file = temp_storage_dir / "todos.json"
        assert data_file.exists()

        # Verify content
        with open(data_file) as f:
            data = json.load(f)

        assert "todos" in data
        assert "next_id" in data
        assert len(data["todos"]) == 2
        assert data["todos"][0]["title"] == "Task 1"
        assert data["todos"][1]["title"] == "Task 2"

    def test_save_with_empty_list(self, storage, temp_storage_dir):
        """Test that save handles empty todo list."""
        storage.save([])

        data_file = temp_storage_dir / "todos.json"
        assert data_file.exists()

        with open(data_file) as f:
            data = json.load(f)

        assert data["todos"] == []

    def test_load_reads_saved_todos(self, storage):
        """Test that load correctly reads saved todos."""
        original_todos = [
            Todo(id=1, title="Task 1", created_at=datetime(2025, 10, 6, 10, 0, 0)),
            Todo(id=2, title="Task 2", completed=True, created_at=datetime(2025, 10, 6, 11, 0, 0)),
        ]

        storage.save(original_todos)
        loaded_todos = storage.load()

        assert len(loaded_todos) == 2
        assert loaded_todos[0].id == 1
        assert loaded_todos[0].title == "Task 1"
        assert loaded_todos[0].completed is False
        assert loaded_todos[1].id == 2
        assert loaded_todos[1].title == "Task 2"
        assert loaded_todos[1].completed is True

    def test_load_handles_corrupted_json(self, storage, temp_storage_dir):
        """Test that load handles corrupted JSON file gracefully."""
        storage.ensure_data_dir()
        data_file = temp_storage_dir / "todos.json"

        # Write invalid JSON
        data_file.write_text("{ invalid json }")

        # Should return empty list and not crash
        todos = storage.load()
        assert todos == []

    def test_load_handles_missing_fields(self, storage, temp_storage_dir):
        """Test that load handles JSON missing required fields."""
        storage.ensure_data_dir()
        data_file = temp_storage_dir / "todos.json"

        # Write JSON with missing 'todos' field
        data_file.write_text('{"next_id": 1}')

        todos = storage.load()
        assert todos == []

    def test_get_next_id_with_no_todos(self, storage):
        """Test get_next_id returns 1 when no todos exist."""
        next_id = storage.get_next_id()
        assert next_id == 1

    def test_get_next_id_with_existing_todos(self, storage):
        """Test get_next_id returns correct next ID."""
        todos = [
            Todo(id=1, title="Task 1", created_at=datetime.now()),
            Todo(id=2, title="Task 2", created_at=datetime.now()),
            Todo(id=5, title="Task 5", created_at=datetime.now()),  # Gap in IDs
        ]

        storage.save(todos)
        next_id = storage.get_next_id()

        # Should be max ID + 1
        assert next_id == 6

    def test_round_trip_save_and_load(self, storage):
        """Test that saving and loading preserves todo data."""
        original = Todo(
            id=42,
            title="Round trip test",
            completed=True,
            created_at=datetime(2025, 10, 6, 12, 0, 0),
            completed_at=datetime(2025, 10, 6, 13, 0, 0),
        )

        storage.save([original])
        loaded = storage.load()

        assert len(loaded) == 1
        assert loaded[0].id == original.id
        assert loaded[0].title == original.title
        assert loaded[0].completed == original.completed
        assert loaded[0].created_at == original.created_at
        assert loaded[0].completed_at == original.completed_at

    def test_save_updates_next_id(self, storage, temp_storage_dir):
        """Test that save correctly updates next_id field."""
        todos = [
            Todo(id=1, title="Task 1", created_at=datetime.now()),
            Todo(id=3, title="Task 3", created_at=datetime.now()),
        ]

        storage.save(todos)

        data_file = temp_storage_dir / "todos.json"
        with open(data_file) as f:
            data = json.load(f)

        # next_id should be max(id) + 1
        assert data["next_id"] == 4

    def test_file_permissions(self, storage, temp_storage_dir):
        """Test that created files have appropriate permissions."""
        todos = [Todo(id=1, title="Task", created_at=datetime.now())]
        storage.save(todos)

        data_file = temp_storage_dir / "todos.json"
        # Verify file is readable and writable by owner
        assert data_file.exists()
        assert data_file.stat().st_mode & 0o600  # At least owner read/write
