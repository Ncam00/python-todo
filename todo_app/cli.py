"""CLI interface using Typer.

This module defines the command-line interface for the todo app.
Each function is decorated with @app.command() to make it a CLI command.
"""

from typing import List
import typer
from rich.console import Console
from rich.table import Table
from todo_app import commands


# Create the Typer app and Rich console
app = typer.Typer(help="A simple command-line todo application.")
console = Console()


@app.command()
def create(title: str) -> None:
    """Create a new todo item.

    TODO: Implement this command:
    1. Call commands.create_todo(title)
    2. Print success message: "[green]✓[/green] Created todo #{id}: \"{title}\""
    3. Catch ValueError and print error message in red
    4. Raise typer.Exit(code=1) on error

    Args:
        title: Description of the todo task
    """
    pass  # Implement create command


@app.command()
def list(
    pending: bool = typer.Option(False, "--pending", help="Show only pending todos"),
    completed: bool = typer.Option(False, "--completed", help="Show only completed todos"),
) -> None:
    """List all todos with optional filtering.

    TODO: Implement this command:
    1. Determine filter_status based on pending/completed flags
    2. Call commands.list_todos(filter_status=filter_status)
    3. If no todos, print "No todos found." and return
    4. Create a Rich table with columns: ID, Status, Created, Task
    5. For each todo, add a row with:
       - ID (cyan color)
       - Status: "[green]✓[/green]" if completed, else "[ ]"
       - Created: formatted as "%Y-%m-%d %H:%M"
       - Title
    6. Print the table
    7. Catch ValueError and print error message

    Args:
        pending: Show only pending todos
        completed: Show only completed todos
    """
    pass  # Implement list command


@app.command()
def complete(todo_ids: List[int]) -> None:
    """Mark one or more todos as completed.

    TODO: Implement this command:
    1. Loop through each todo_id in todo_ids
    2. Call commands.complete_todo(todo_id)
    3. Print success message: "[green]✓[/green] Completed todo #{id}: \"{title}\""
    4. Catch ValueError and print error message
    5. Raise typer.Exit(code=1) on error

    Args:
        todo_ids: IDs of todos to complete
    """
    pass  # Implement complete command


@app.command()
def delete(todo_ids: List[int]) -> None:
    """Delete one or more todos.

    TODO: Implement this command:
    1. Loop through each todo_id in todo_ids
    2. Call commands.delete_todo(todo_id)
    3. Print success message: "[green]✓[/green] Deleted todo #{id}"
    4. Catch ValueError and print error message
    5. Raise typer.Exit(code=1) on error

    Args:
        todo_ids: IDs of todos to delete
    """
    pass  # Implement delete command


@app.command()
def show(todo_id: int) -> None:
    """Show details of a specific todo.

    TODO: Implement this command:
    1. Call commands.show_todo(todo_id)
    2. Print todo details:
       - "[bold]Todo #{id}[/bold]"
       - "Title: {title}"
       - "Status: Completed" or "Status: Pending"
       - "Created: {created_at in format '%Y-%m-%d %H:%M:%S'}"
       - "Completed: {completed_at}" (only if completed)
    3. Catch ValueError and print error message
    4. Raise typer.Exit(code=1) on error

    Args:
        todo_id: ID of the todo to show
    """
    pass  # Implement show command


@app.command()
def clear() -> None:
    """Clear all completed todos.

    TODO: Implement this command:
    1. Call commands.clear_completed()
    2. If count > 0, print: "[green]✓[/green] Cleared {count} completed todo(s)"
    3. If count == 0, print: "No completed todos to clear"
    """
    pass  # Implement clear command


# This allows running the CLI directly with: python -m todo_app.cli
if __name__ == "__main__":
    app()
