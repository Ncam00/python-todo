"""CLI interface using Typer."""

from typing import List, Optional
import typer
from rich.console import Console
from rich.table import Table
from todo_app import commands


app = typer.Typer(help="A simple command-line todo application.")
console = Console()


@app.command()
def create(title: str) -> None:
    """Create a new todo item.

    Args:
        title: Description of the todo task
    """
    try:
        todo = commands.create_todo(title)
        console.print(f"[green]✓[/green] Created todo #{todo.id}: \"{todo.title}\"")
    except ValueError as e:
        console.print(f"[red] Error:[/red] {e}")
        raise typer.Exit(code=1)


@app.command()
def list(
    pending: bool = typer.Option(False, "--pending", help="Show only pending todos"),
    completed: bool = typer.Option(False, "--completed", help="Show only completed todos"),
) -> None:
    """List all todos with optional filtering.

    Args:
        pending: Show only pending todos
        completed: Show only completed todos
    """
    try:
        # Determine filter
        filter_status = None
        if pending:
            filter_status = "pending"
        elif completed:
            filter_status = "completed"

        todos = commands.list_todos(filter_status=filter_status)

        if not todos:
            console.print("No todos found.")
            return

        # Create table
        table = Table(show_header=True, header_style="bold")
        table.add_column("ID", style="cyan", width=4)
        table.add_column("Status", width=8)
        table.add_column("Created", style="dim")
        table.add_column("Task")

        for todo in todos:
            status = "[green]✓[/green]" if todo.completed else "[ ]"
            created = todo.created_at.strftime("%Y-%m-%d %H:%M")
            table.add_row(str(todo.id), status, created, todo.title)

        console.print(table)

    except ValueError as e:
        console.print(f"[red] Error:[/red] {e}")
        raise typer.Exit(code=1)


@app.command()
def complete(todo_ids: List[int]) -> None:
    """Mark one or more todos as completed.

    Args:
        todo_ids: IDs of todos to complete
    """
    for todo_id in todo_ids:
        try:
            todo = commands.complete_todo(todo_id)
            console.print(f"[green]✓[/green] Completed todo #{todo.id}: \"{todo.title}\"")
        except ValueError as e:
            console.print(f"[red] Error:[/red] {e}")
            raise typer.Exit(code=1)


@app.command()
def delete(todo_ids: List[int]) -> None:
    """Delete one or more todos.

    Args:
        todo_ids: IDs of todos to delete
    """
    for todo_id in todo_ids:
        try:
            commands.delete_todo(todo_id)
            console.print(f"[green]✓[/green] Deleted todo #{todo_id}")
        except ValueError as e:
            console.print(f"[red] Error:[/red] {e}")
            raise typer.Exit(code=1)


@app.command()
def show(todo_id: int) -> None:
    """Show details of a specific todo.

    Args:
        todo_id: ID of the todo to show
    """
    try:
        todo = commands.show_todo(todo_id)

        console.print(f"\n[bold]Todo #{todo.id}[/bold]")
        console.print(f"Title: {todo.title}")
        console.print(f"Status: {'Completed' if todo.completed else 'Pending'}")
        console.print(f"Created: {todo.created_at.strftime('%Y-%m-%d %H:%M:%S')}")

        if todo.completed_at:
            console.print(f"Completed: {todo.completed_at.strftime('%Y-%m-%d %H:%M:%S')}")

        console.print()

    except ValueError as e:
        console.print(f"[red] Error:[/red] {e}")
        raise typer.Exit(code=1)


@app.command()
def clear() -> None:
    """Clear all completed todos."""
    count = commands.clear_completed()

    if count > 0:
        console.print(f"[green]✓[/green] Cleared {count} completed todo(s)")
    else:
        console.print("No completed todos to clear")


if __name__ == "__main__":
    app()
