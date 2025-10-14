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
    try:
        todo = commands.create_todo(title)
        console.print(f"[green]✓[/green] Created todo #{todo.id}: \"{todo.title}\"")
    except ValueError as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(code=1)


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
    try:
        # Determine filter_status based on flags
        filter_status = None
        if pending and completed:
            console.print("[red]Error: Cannot specify both --pending and --completed[/red]")
            raise typer.Exit(code=1)
        elif pending:
            filter_status = "pending"
        elif completed:
            filter_status = "completed"

        # Get todos
        todos = commands.list_todos(filter_status=filter_status)
        
        if not todos:
            console.print("No todos found.")
            return

        # Create Rich table
        table = Table()
        table.add_column("ID", style="cyan", no_wrap=True)
        table.add_column("Status", no_wrap=True)
        table.add_column("Created", no_wrap=True)
        table.add_column("Task")

        # Add rows
        for todo in todos:
            status = "[green]✓[/green]" if todo.completed else "[ ]"
            created = todo.created_at.strftime("%Y-%m-%d %H:%M")
            table.add_row(str(todo.id), status, created, todo.title)

        console.print(table)
    
    except ValueError as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(code=1)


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
    try:
        for todo_id in todo_ids:
            todo = commands.complete_todo(todo_id)
            console.print(f"[green]✓[/green] Completed todo #{todo.id}: \"{todo.title}\"")
    except ValueError as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(code=1)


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
    try:
        for todo_id in todo_ids:
            success = commands.delete_todo(todo_id)
            if success:
                console.print(f"[green]✓[/green] Deleted todo #{todo_id}")
    except ValueError as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(code=1)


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
    try:
        todo = commands.show_todo(todo_id)
        
        console.print(f"[bold]Todo #{todo.id}[/bold]")
        console.print(f"Title: {todo.title}")
        console.print(f"Status: {'Completed' if todo.completed else 'Pending'}")
        console.print(f"Created: {todo.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
        
        if todo.completed and todo.completed_at:
            console.print(f"Completed: {todo.completed_at.strftime('%Y-%m-%d %H:%M:%S')}")
    
    except ValueError as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(code=1)


@app.command()
def clear() -> None:
    """Clear all completed todos.

    TODO: Implement this command:
    1. Call commands.clear_completed()
    2. If count > 0, print: "[green]✓[/green] Cleared {count} completed todo(s)"
    3. If count == 0, print: "No completed todos to clear"
    """
    count = commands.clear_completed()
    
    if count > 0:
        console.print(f"[green]✓[/green] Cleared {count} completed todo(s)")
    else:
        console.print("No completed todos to clear")


# This allows running the CLI directly with: python -m todo_app.cli
if __name__ == "__main__":
    app()
