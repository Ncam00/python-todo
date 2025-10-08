"""Tests for the CLI interface.

This file contains tests for the Typer CLI commands.
Write tests to verify the CLI works correctly.

Run tests with: uv run pytest tests/test_cli.py -v
"""

from typer.testing import CliRunner
from todo_app.cli import app
from todo_app.storage import TodoStorage
import pytest


runner = CliRunner()


class TestCLI:
    """Test cases for CLI commands."""

    @pytest.fixture
    def temp_storage(self, tmp_path):
        """Create a temporary storage for testing."""
        return TodoStorage(data_dir=tmp_path)

    # TODO: Write tests for create command
    def test_create_command(self):
        """Test the create command."""
        pass

    def test_create_command_with_empty_title(self):
        """Test create with empty title shows error."""
        pass

    # TODO: Write tests for list command
    def test_list_command(self):
        """Test the list command."""
        pass

    def test_list_command_with_filter(self):
        """Test list with --pending and --completed filters."""
        pass

    # TODO: Write tests for complete command
    def test_complete_command(self):
        """Test the complete command."""
        pass

    # TODO: Write tests for delete command
    def test_delete_command(self):
        """Test the delete command."""
        pass

    # TODO: Write tests for show command
    def test_show_command(self):
        """Test the show command."""
        pass

    # TODO: Write tests for clear command
    def test_clear_command(self):
        """Test the clear command."""
        pass

    # Add more tests...
