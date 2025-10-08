"""Tests for command business logic."""

from datetime import datetime
import pytest
from pathlib import Path
from todo_app.commands import (
    create_todo,
    list_todos,
    complete_todo,
    delete_todo,
    show_todo,
    clear_completed,
)
from todo_app.models import Todo
from todo_app.storage import TodoStorage


@pytest.fixture
def temp_storage(tmp_path):
    """Create a temporary storage for testing."""
    storage_dir = tmp_path / ".todo-app"
    return TodoStorage(data_dir=storage_dir)


@pytest.fixture
def sample_todos(temp_storage):
    """Create sample todos for testing."""
    todos = [
        Todo(id=1, title="Task 1", completed=False, created_at=datetime(2025, 10, 6, 10, 0, 0)),
        Todo(id=2, title="Task 2", completed=True, created_at=datetime(2025, 10, 6, 11, 0, 0)),
        Todo(id=3, title="Task 3", completed=False, created_at=datetime(2025, 10, 6, 12, 0, 0)),
    ]
    temp_storage.save(todos)
    return temp_storage


class TestCreateTodo:
    """Tests for create_todo command."""

    def test_create_todo_with_valid_title(self, temp_storage):
        """Test creating a todo with valid title."""
        todo = create_todo("Buy groceries", storage=temp_storage)

        assert todo.id == 1
        assert todo.title == "Buy groceries"
        assert todo.completed is False
        assert isinstance(todo.created_at, datetime)

        # Verify it was saved
        saved_todos = temp_storage.load()
        assert len(saved_todos) == 1
        assert saved_todos[0].title == "Buy groceries"

    def test_create_todo_increments_id(self, sample_todos):
        """Test that creating todos increments IDs correctly."""
        todo1 = create_todo("Task 4", storage=sample_todos)
        todo2 = create_todo("Task 5", storage=sample_todos)

        assert todo1.id == 4
        assert todo2.id == 5

    def test_create_todo_strips_whitespace(self, temp_storage):
        """Test that create_todo strips whitespace from title."""
        todo = create_todo("  Spaced task  ", storage=temp_storage)
        assert todo.title == "Spaced task"

    def test_create_todo_rejects_empty_title(self, temp_storage):
        """Test that creating todo with empty title raises error."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            create_todo("", storage=temp_storage)

    def test_create_todo_rejects_long_title(self, temp_storage):
        """Test that title over 200 chars raises error."""
        long_title = "a" * 201
        with pytest.raises(ValueError, match="Title must be 200 characters or less"):
            create_todo(long_title, storage=temp_storage)


class TestListTodos:
    """Tests for list_todos command."""

    def test_list_all_todos(self, sample_todos):
        """Test listing all todos."""
        todos = list_todos(storage=sample_todos)

        assert len(todos) == 3
        assert todos[0].title == "Task 1"
        assert todos[1].title == "Task 2"
        assert todos[2].title == "Task 3"

    def test_list_pending_todos_only(self, sample_todos):
        """Test filtering for pending todos."""
        todos = list_todos(filter_status="pending", storage=sample_todos)

        assert len(todos) == 2
        assert todos[0].title == "Task 1"
        assert todos[1].title == "Task 3"
        assert all(not todo.completed for todo in todos)

    def test_list_completed_todos_only(self, sample_todos):
        """Test filtering for completed todos."""
        todos = list_todos(filter_status="completed", storage=sample_todos)

        assert len(todos) == 1
        assert todos[0].title == "Task 2"
        assert todos[0].completed is True

    def test_list_empty_todos(self, temp_storage):
        """Test listing when no todos exist."""
        todos = list_todos(storage=temp_storage)
        assert todos == []

    def test_list_invalid_filter_raises_error(self, sample_todos):
        """Test that invalid filter raises ValueError."""
        with pytest.raises(ValueError, match="Invalid filter"):
            list_todos(filter_status="invalid", storage=sample_todos)


class TestCompleteTodo:
    """Tests for complete_todo command."""

    def test_complete_existing_todo(self, sample_todos):
        """Test completing an existing todo."""
        todo = complete_todo(1, storage=sample_todos)

        assert todo.id == 1
        assert todo.completed is True
        assert todo.completed_at is not None
        assert isinstance(todo.completed_at, datetime)

        # Verify it was saved
        todos = sample_todos.load()
        assert todos[0].completed is True

    def test_complete_already_completed_todo(self, sample_todos):
        """Test completing an already completed todo."""
        todo = complete_todo(2, storage=sample_todos)

        # Should still work without error
        assert todo.completed is True

    def test_complete_nonexistent_todo_raises_error(self, sample_todos):
        """Test completing non-existent todo raises error."""
        with pytest.raises(ValueError, match="Todo with ID 999 not found"):
            complete_todo(999, storage=sample_todos)

    def test_complete_todo_persists_completion_time(self, sample_todos):
        """Test that completion time is persisted."""
        before = datetime.now()
        todo = complete_todo(1, storage=sample_todos)
        after = datetime.now()

        assert todo.completed_at >= before
        assert todo.completed_at <= after


class TestDeleteTodo:
    """Tests for delete_todo command."""

    def test_delete_existing_todo(self, sample_todos):
        """Test deleting an existing todo."""
        result = delete_todo(2, storage=sample_todos)

        assert result is True

        # Verify it was deleted
        todos = sample_todos.load()
        assert len(todos) == 2
        assert all(todo.id != 2 for todo in todos)

    def test_delete_nonexistent_todo_raises_error(self, sample_todos):
        """Test deleting non-existent todo raises error."""
        with pytest.raises(ValueError, match="Todo with ID 999 not found"):
            delete_todo(999, storage=sample_todos)

    def test_delete_last_todo(self, temp_storage):
        """Test deleting the only todo."""
        create_todo("Only task", storage=temp_storage)
        result = delete_todo(1, storage=temp_storage)

        assert result is True
        todos = temp_storage.load()
        assert len(todos) == 0


class TestShowTodo:
    """Tests for show_todo command."""

    def test_show_existing_todo(self, sample_todos):
        """Test showing details of existing todo."""
        todo = show_todo(1, storage=sample_todos)

        assert todo.id == 1
        assert todo.title == "Task 1"
        assert todo.completed is False

    def test_show_nonexistent_todo_raises_error(self, sample_todos):
        """Test showing non-existent todo raises error."""
        with pytest.raises(ValueError, match="Todo with ID 999 not found"):
            show_todo(999, storage=sample_todos)


class TestClearCompleted:
    """Tests for clear_completed command."""

    def test_clear_completed_todos(self, sample_todos):
        """Test clearing all completed todos."""
        count = clear_completed(storage=sample_todos)

        assert count == 1  # One completed todo was removed

        # Verify only pending todos remain
        todos = sample_todos.load()
        assert len(todos) == 2
        assert all(not todo.completed for todo in todos)

    def test_clear_completed_with_no_completed_todos(self, temp_storage):
        """Test clearing when no completed todos exist."""
        create_todo("Pending task", storage=temp_storage)
        count = clear_completed(storage=temp_storage)

        assert count == 0

        # Verify todo still exists
        todos = temp_storage.load()
        assert len(todos) == 1

    def test_clear_completed_with_all_completed(self, temp_storage):
        """Test clearing when all todos are completed."""
        todo1 = create_todo("Task 1", storage=temp_storage)
        todo2 = create_todo("Task 2", storage=temp_storage)

        complete_todo(todo1.id, storage=temp_storage)
        complete_todo(todo2.id, storage=temp_storage)

        count = clear_completed(storage=temp_storage)

        assert count == 2
        todos = temp_storage.load()
        assert len(todos) == 0
