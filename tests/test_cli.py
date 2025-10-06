"""Tests for CLI interface."""

from typer.testing import CliRunner
import pytest
from pathlib import Path
from todo_app.cli import app
from todo_app.storage import TodoStorage
from todo_app.models import Todo
from datetime import datetime


runner = CliRunner()


@pytest.fixture
def temp_storage_dir(tmp_path, monkeypatch):
    """Set up temporary storage directory for CLI tests."""
    storage_dir = tmp_path / ".todo-app"
    # Monkeypatch Path.home() to return temp directory
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    return storage_dir


class TestCreateCommand:
    """Tests for create command."""

    def test_create_todo_success(self, temp_storage_dir):
        """Test creating a todo via CLI."""
        result = runner.invoke(app, ["create", "Buy groceries"])

        assert result.exit_code == 0
        assert "Created todo" in result.stdout
        assert "Buy groceries" in result.stdout

    def test_create_todo_with_quotes(self, temp_storage_dir):
        """Test creating todo with quoted title."""
        result = runner.invoke(app, ["create", "Task with spaces"])

        assert result.exit_code == 0
        assert "Task with spaces" in result.stdout

    def test_create_todo_empty_title_fails(self, temp_storage_dir):
        """Test that empty title shows error."""
        result = runner.invoke(app, ["create", ""])

        assert result.exit_code != 0
        assert "Title cannot be empty" in result.stdout


class TestListCommand:
    """Tests for list command."""

    def test_list_empty_todos(self, temp_storage_dir):
        """Test listing when no todos exist."""
        result = runner.invoke(app, ["list"])

        assert result.exit_code == 0
        assert "No todos" in result.stdout or "0" in result.stdout

    def test_list_todos(self, temp_storage_dir, monkeypatch):
        """Test listing todos."""
        # Create some todos first
        runner.invoke(app, ["create", "Task 1"])
        runner.invoke(app, ["create", "Task 2"])

        result = runner.invoke(app, ["list"])

        assert result.exit_code == 0
        assert "Task 1" in result.stdout
        assert "Task 2" in result.stdout

    def test_list_pending_filter(self, temp_storage_dir):
        """Test listing only pending todos."""
        # Create and complete a todo
        runner.invoke(app, ["create", "Task 1"])
        runner.invoke(app, ["create", "Task 2"])
        runner.invoke(app, ["complete", "1"])

        result = runner.invoke(app, ["list", "--pending"])

        assert result.exit_code == 0
        assert "Task 2" in result.stdout

    def test_list_completed_filter(self, temp_storage_dir):
        """Test listing only completed todos."""
        runner.invoke(app, ["create", "Task 1"])
        runner.invoke(app, ["complete", "1"])

        result = runner.invoke(app, ["list", "--completed"])

        assert result.exit_code == 0
        assert "Task 1" in result.stdout


class TestCompleteCommand:
    """Tests for complete command."""

    def test_complete_todo_success(self, temp_storage_dir):
        """Test completing a todo."""
        runner.invoke(app, ["create", "Task to complete"])
        result = runner.invoke(app, ["complete", "1"])

        assert result.exit_code == 0
        assert "Completed" in result.stdout or "completed" in result.stdout

    def test_complete_multiple_todos(self, temp_storage_dir):
        """Test completing multiple todos."""
        runner.invoke(app, ["create", "Task 1"])
        runner.invoke(app, ["create", "Task 2"])

        result = runner.invoke(app, ["complete", "1", "2"])

        assert result.exit_code == 0

    def test_complete_nonexistent_todo_fails(self, temp_storage_dir):
        """Test completing non-existent todo shows error."""
        result = runner.invoke(app, ["complete", "999"])

        assert result.exit_code != 0
        assert "not found" in result.stdout.lower()


class TestDeleteCommand:
    """Tests for delete command."""

    def test_delete_todo_success(self, temp_storage_dir):
        """Test deleting a todo."""
        runner.invoke(app, ["create", "Task to delete"])
        result = runner.invoke(app, ["delete", "1"])

        assert result.exit_code == 0
        assert "Deleted" in result.stdout or "deleted" in result.stdout

    def test_delete_multiple_todos(self, temp_storage_dir):
        """Test deleting multiple todos."""
        runner.invoke(app, ["create", "Task 1"])
        runner.invoke(app, ["create", "Task 2"])

        result = runner.invoke(app, ["delete", "1", "2"])

        assert result.exit_code == 0

    def test_delete_nonexistent_todo_fails(self, temp_storage_dir):
        """Test deleting non-existent todo shows error."""
        result = runner.invoke(app, ["delete", "999"])

        assert result.exit_code != 0
        assert "not found" in result.stdout.lower()


class TestShowCommand:
    """Tests for show command."""

    def test_show_todo_success(self, temp_storage_dir):
        """Test showing todo details."""
        runner.invoke(app, ["create", "Task details"])
        result = runner.invoke(app, ["show", "1"])

        assert result.exit_code == 0
        assert "Task details" in result.stdout

    def test_show_nonexistent_todo_fails(self, temp_storage_dir):
        """Test showing non-existent todo shows error."""
        result = runner.invoke(app, ["show", "999"])

        assert result.exit_code != 0
        assert "not found" in result.stdout.lower()


class TestClearCommand:
    """Tests for clear command."""

    def test_clear_completed_todos(self, temp_storage_dir):
        """Test clearing completed todos."""
        runner.invoke(app, ["create", "Task 1"])
        runner.invoke(app, ["create", "Task 2"])
        runner.invoke(app, ["complete", "1"])

        result = runner.invoke(app, ["clear"])

        assert result.exit_code == 0
        assert "cleared" in result.stdout.lower() or "removed" in result.stdout.lower()

    def test_clear_with_no_completed_todos(self, temp_storage_dir):
        """Test clearing when no completed todos exist."""
        runner.invoke(app, ["create", "Task 1"])

        result = runner.invoke(app, ["clear"])

        assert result.exit_code == 0
