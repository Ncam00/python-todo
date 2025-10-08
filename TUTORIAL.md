# Python Todo App - Programming Tutorial

Welcome! This tutorial will guide you through building a complete command-line todo application in Python. By the end, you'll have a fully functional app with file persistence, beautiful output formatting, and comprehensive tests.

## What You'll Build

A CLI todo app with commands like:
- `./todo create "Buy groceries"` - Create new todos
- `./todo list` - List all todos in a formatted table
- `./todo complete 1` - Mark todos as done
- `./todo delete 1` - Remove todos
- `./todo show 1` - Show todo details
- `./todo clear` - Remove all completed todos

## What You'll Learn

- Python dataclasses for data modeling
- JSON file I/O for persistence
- Type hints and validation
- Building CLIs with Typer
- Test-Driven Development (TDD)
- Error handling and user experience
- Rich terminal formatting

## Prerequisites

- Python 3.10+ installed
- `uv` package manager installed
- Basic Python knowledge (functions, classes, loops)
- Familiarity with the command line

## Project Structure

```
python-todo/
├── todo_app/           # Application source code
│   ├── models.py       # Todo data model
│   ├── storage.py      # File I/O and persistence
│   ├── commands.py     # Business logic
│   └── cli.py          # Command-line interface
├── tests/              # Test suite
│   ├── test_models.py
│   ├── test_storage.py
│   ├── test_commands.py
│   └── test_cli.py
├── todo                # Executable script
└── pyproject.toml      # Project dependencies
```

## Architecture

The app follows a clean layered architecture:

```
CLI Layer (cli.py)
    ↓
Commands Layer (commands.py)
    ↓
Storage Layer (storage.py)
    ↓
Models Layer (models.py)
```

Each layer has a specific responsibility and doesn't skip layers.

---

# Part 1: Data Model (models.py)

The `Todo` class represents a single todo item. You'll use Python's `dataclass` decorator to reduce boilerplate.

## Step 1.1: Define the Todo Fields

Open `todo_app/models.py` and replace the `pass` statement in the `Todo` class with these fields:

```python
id: int
title: str
completed: bool = False
created_at: datetime = field(default_factory=datetime.now)
completed_at: Optional[datetime] = None
```

**What this does:**
- `id`: Unique identifier for each todo
- `title`: The task description
- `completed`: Whether it's done (defaults to False)
- `created_at`: Auto-set to current time when created
- `completed_at`: Set when the todo is marked complete

**Note:** You'll need to import `field` from `dataclasses`:
```python
from dataclasses import dataclass, field
```

## Step 1.2: Implement Validation

In the `__post_init__` method, add validation logic:

```python
def __post_init__(self):
    # Strip whitespace from title
    self.title = self.title.strip()

    # Validate title is not empty
    if not self.title:
        raise ValueError("Title cannot be empty")

    # Validate title is not too long
    if len(self.title) > 200:
        raise ValueError("Title must be 200 characters or less")
```

**Why validation matters:** This prevents bad data from entering your system early.

## Step 1.3: Implement Serialization (to_dict)

The `to_dict` method converts a Todo object to a dictionary for JSON storage:

```python
def to_dict(self) -> dict:
    return {
        "id": self.id,
        "title": self.title,
        "completed": self.completed,
        "created_at": self.created_at.isoformat(),
        "completed_at": self.completed_at.isoformat() if self.completed_at else None,
    }
```

**Key points:**
- Use `.isoformat()` to convert datetime objects to strings
- Handle None values (completed_at might be None)

## Step 1.4: Implement Deserialization (from_dict)

The `from_dict` classmethod creates a Todo from a dictionary:

```python
@classmethod
def from_dict(cls, data: dict) -> "Todo":
    return cls(
        id=data["id"],
        title=data["title"],
        completed=data["completed"],
        created_at=datetime.fromisoformat(data["created_at"]),
        completed_at=(
            datetime.fromisoformat(data["completed_at"])
            if data["completed_at"]
            else None
        ),
    )
```

**Key points:**
- Use `datetime.fromisoformat()` to convert strings back to datetime
- Handle None for completed_at

## Step 1.5: Test Your Model

Run the model tests:

```bash
uv run pytest tests/test_models.py -v
```

All tests should fail initially (RED phase). As you implement each method, tests will pass (GREEN phase).

**Exercise:** Implement the test functions in `tests/test_models.py`. Hints are provided in the docstrings.

---

# Part 2: Storage Layer (storage.py)

The `TodoStorage` class handles reading and writing todos to a JSON file.

## Step 2.1: Implement ensure_data_dir

```python
def ensure_data_dir(self) -> None:
    self.data_dir.mkdir(parents=True, exist_ok=True)
```

**What this does:**
- Creates the data directory if it doesn't exist
- `parents=True`: Creates parent directories if needed
- `exist_ok=True`: Doesn't error if directory already exists

## Step 2.2: Implement load

```python
def load(self) -> List[Todo]:
    # Return empty list if file doesn't exist
    if not self.data_file.exists():
        return []

    try:
        # Read and parse JSON file
        with open(self.data_file, "r") as f:
            data = json.load(f)

        # Validate structure
        if not isinstance(data, dict) or "todos" not in data:
            return []

        # Convert dictionaries to Todo objects
        return [Todo.from_dict(todo_data) for todo_data in data["todos"]]

    except (json.JSONDecodeError, KeyError, ValueError):
        # Handle corrupted or invalid files gracefully
        return []
```

**Key points:**
- Always handle errors gracefully (don't crash!)
- Return empty list instead of raising exceptions
- Validate the data structure before processing

## Step 2.3: Implement save

```python
def save(self, todos: List[Todo]) -> None:
    # Ensure directory exists
    self.ensure_data_dir()

    # Calculate next ID
    next_id = max(todo.id for todo in todos) + 1 if todos else 1

    # Create data structure
    data = {
        "next_id": next_id,
        "todos": [todo.to_dict() for todo in todos],
    }

    # Write to JSON file
    with open(self.data_file, "w") as f:
        json.dump(data, f, indent=2)

    # Set file permissions (owner read/write only)
    self.data_file.chmod(0o600)
```

**Key points:**
- `indent=2` makes JSON human-readable
- File permissions prevent other users from reading your todos
- Store next_id for efficient ID generation

## Step 2.4: Implement get_next_id

```python
def get_next_id(self) -> int:
    todos = self.load()
    if not todos:
        return 1
    return max(todo.id for todo in todos) + 1
```

**What this does:**
- Returns 1 if no todos exist
- Otherwise returns the highest ID + 1

## Step 2.5: Test Your Storage

Run the storage tests:

```bash
uv run pytest tests/test_storage.py -v
```

**Exercise:** Implement the test functions in `tests/test_storage.py`.

---

# Part 3: Business Logic (commands.py)

The `commands` module contains functions for each todo operation. Each function uses the storage layer to persist changes.

## Step 3.1: Implement create_todo

```python
def create_todo(title: str, storage: Optional[TodoStorage] = None) -> Todo:
    # Use provided storage or create default
    if storage is None:
        storage = TodoStorage()

    # Get next available ID
    next_id = storage.get_next_id()

    # Create todo (validation happens automatically in __post_init__)
    todo = Todo(id=next_id, title=title, created_at=datetime.now())

    # Load existing todos
    todos = storage.load()

    # Add new todo
    todos.append(todo)

    # Save all todos
    storage.save(todos)

    return todo
```

**Pattern:** Load → Modify → Save. This pattern is used throughout.

## Step 3.2: Implement list_todos

```python
def list_todos(
    filter_status: Optional[str] = None, storage: Optional[TodoStorage] = None
) -> List[Todo]:
    if storage is None:
        storage = TodoStorage()

    # Validate filter
    if filter_status not in [None, "pending", "completed"]:
        raise ValueError(f"Invalid filter: {filter_status}")

    # Load all todos
    todos = storage.load()

    # Apply filter
    if filter_status == "pending":
        return [todo for todo in todos if not todo.completed]
    elif filter_status == "completed":
        return [todo for todo in todos if todo.completed]
    else:
        return todos
```

**Key points:**
- Validate input early
- Use list comprehensions for filtering
- Return unfiltered list if filter_status is None

## Step 3.3: Implement complete_todo

```python
def complete_todo(todo_id: int, storage: Optional[TodoStorage] = None) -> Todo:
    if storage is None:
        storage = TodoStorage()

    # Load todos
    todos = storage.load()

    # Find the todo
    todo = None
    for t in todos:
        if t.id == todo_id:
            todo = t
            break

    if todo is None:
        raise ValueError(f"Todo with ID {todo_id} not found")

    # Mark as completed
    todo.completed = True
    todo.completed_at = datetime.now()

    # Save updated todos
    storage.save(todos)

    return todo
```

**Pattern:** Load → Find → Modify → Save

## Step 3.4: Implement delete_todo

```python
def delete_todo(todo_id: int, storage: Optional[TodoStorage] = None) -> bool:
    if storage is None:
        storage = TodoStorage()

    # Load todos
    todos = storage.load()

    # Find the todo
    todo = None
    for t in todos:
        if t.id == todo_id:
            todo = t
            break

    if todo is None:
        raise ValueError(f"Todo with ID {todo_id} not found")

    # Remove it
    todos.remove(todo)

    # Save updated list
    storage.save(todos)

    return True
```

## Step 3.5: Implement show_todo

```python
def show_todo(todo_id: int, storage: Optional[TodoStorage] = None) -> Todo:
    if storage is None:
        storage = TodoStorage()

    # Load todos
    todos = storage.load()

    # Find and return the todo
    for todo in todos:
        if todo.id == todo_id:
            return todo

    raise ValueError(f"Todo with ID {todo_id} not found")
```

## Step 3.6: Implement clear_completed

```python
def clear_completed(storage: Optional[TodoStorage] = None) -> int:
    if storage is None:
        storage = TodoStorage()

    # Load todos
    todos = storage.load()

    # Count completed todos
    completed_count = sum(1 for todo in todos if todo.completed)

    # Keep only pending todos
    pending_todos = [todo for todo in todos if not todo.completed]

    # Save filtered list
    storage.save(pending_todos)

    return completed_count
```

## Step 3.7: Test Your Commands

```bash
uv run pytest tests/test_commands.py -v
```

**Exercise:** Implement the test functions in `tests/test_commands.py`.

---

# Part 4: CLI Interface (cli.py)

The CLI layer uses Typer to create command-line commands. Each function is decorated with `@app.command()`.

## Step 4.1: Implement create Command

```python
@app.command()
def create(title: str) -> None:
    try:
        todo = commands.create_todo(title)
        console.print(f"[green]✓[/green] Created todo #{todo.id}: \"{todo.title}\"")
    except ValueError as e:
        console.print(f"[red]✗ Error:[/red] {e}")
        raise typer.Exit(code=1)
```

**Pattern:**
1. Call the command function
2. Print success message with Rich formatting
3. Catch errors and display them nicely
4. Exit with error code 1 on failure

## Step 4.2: Implement list Command

```python
@app.command()
def list(
    pending: bool = typer.Option(False, "--pending", help="Show only pending todos"),
    completed: bool = typer.Option(False, "--completed", help="Show only completed todos"),
) -> None:
    try:
        # Determine filter
        filter_status = None
        if pending:
            filter_status = "pending"
        elif completed:
            filter_status = "completed"

        # Get todos
        todos = commands.list_todos(filter_status=filter_status)

        if not todos:
            console.print("No todos found.")
            return

        # Create Rich table
        table = Table(show_header=True, header_style="bold")
        table.add_column("ID", style="cyan", width=4)
        table.add_column("Status", width=8)
        table.add_column("Created", style="dim")
        table.add_column("Task")

        # Add rows
        for todo in todos:
            status = "[green]✓[/green]" if todo.completed else "[ ]"
            created = todo.created_at.strftime("%Y-%m-%d %H:%M")
            table.add_row(str(todo.id), status, created, todo.title)

        console.print(table)

    except ValueError as e:
        console.print(f"[red]✗ Error:[/red] {e}")
        raise typer.Exit(code=1)
```

**Rich Tables:**
- Create table with `Table()`
- Add columns with styling
- Add rows for each todo
- Print the table

## Step 4.3: Implement complete Command

```python
@app.command()
def complete(todo_ids: List[int]) -> None:
    for todo_id in todo_ids:
        try:
            todo = commands.complete_todo(todo_id)
            console.print(f"[green]✓[/green] Completed todo #{todo.id}: \"{todo.title}\"")
        except ValueError as e:
            console.print(f"[red]✗ Error:[/red] {e}")
            raise typer.Exit(code=1)
```

**Note:** `todo_ids: List[int]` allows completing multiple todos at once:
```bash
./todo complete 1 2 3
```

## Step 4.4: Implement delete Command

```python
@app.command()
def delete(todo_ids: List[int]) -> None:
    for todo_id in todo_ids:
        try:
            commands.delete_todo(todo_id)
            console.print(f"[green]✓[/green] Deleted todo #{todo_id}")
        except ValueError as e:
            console.print(f"[red]✗ Error:[/red] {e}")
            raise typer.Exit(code=1)
```

## Step 4.5: Implement show Command

```python
@app.command()
def show(todo_id: int) -> None:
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
        console.print(f"[red]✗ Error:[/red] {e}")
        raise typer.Exit(code=1)
```

## Step 4.6: Implement clear Command

```python
@app.command()
def clear() -> None:
    count = commands.clear_completed()

    if count > 0:
        console.print(f"[green]✓[/green] Cleared {count} completed todo(s)")
    else:
        console.print("No completed todos to clear")
```

## Step 4.7: Test Your CLI

```bash
uv run pytest tests/test_cli.py -v
```

**Exercise:** Implement the test functions in `tests/test_cli.py`.

**Hint:** Use `CliRunner` from Typer for testing:
```python
from typer.testing import CliRunner
runner = CliRunner()
result = runner.invoke(app, ["create", "Test todo"])
assert result.exit_code == 0
```

---

# Part 5: Make It Executable

## Step 5.1: Verify the todo Script

The `todo` script should already exist with this content:

```python
#!/usr/bin/env python3
from todo_app.cli import app

if __name__ == "__main__":
    app()
```

## Step 5.2: Make It Executable

```bash
chmod +x todo
```

## Step 5.3: Test It!

```bash
./todo --help
./todo create "Buy groceries"
./todo create "Write code"
./todo list
./todo complete 1
./todo list
./todo show 1
./todo delete 2
./todo clear
```

---

# Part 6: Run All Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=todo_app --cov-report=term-missing

# Target: 90%+ coverage
```

---

# Challenges & Extensions

Once you've completed the basic implementation, try these extensions:

## Challenge 1: Edit Command
Add a command to edit a todo's title:
```bash
./todo edit 1 "New title"
```

## Challenge 2: Due Dates
Add optional due dates to todos:
- Add `due_date: Optional[datetime]` field
- Update serialization/deserialization
- Add `--due` option to create command
- Show overdue todos in red

## Challenge 3: Priority Levels
Add priority (High/Medium/Low):
- Add `priority: str` field
- Validate priority values
- Sort list by priority
- Color-code by priority

## Challenge 4: Search
Add a search command:
```bash
./todo search "groceries"
```

## Challenge 5: Archive
Instead of deleting, archive completed todos:
- Add `archived: bool` field
- Create separate archive file
- Add `./todo archive` command
- Add `./todo list --archived`

## Challenge 6: Export
Export todos to different formats:
```bash
./todo export --format json
./todo export --format csv
./todo export --format markdown
```

## Challenge 7: Import
Import todos from a file:
```bash
./todo import todos.json
```

## Challenge 8: Categories/Tags
Add tags to organize todos:
- Add `tags: List[str]` field
- Add `./todo tag 1 work urgent`
- Filter by tags: `./todo list --tag work`

---

# Testing Best Practices

## Write Tests First (TDD)

1. **RED:** Write a failing test
2. **GREEN:** Write minimal code to pass
3. **REFACTOR:** Improve code while keeping tests green

## Test Coverage Goals

- **Models:** Test all validation rules
- **Storage:** Test file I/O, error handling
- **Commands:** Test business logic, edge cases
- **CLI:** Test user-facing behavior

## Use Fixtures

```python
@pytest.fixture
def temp_storage(tmp_path):
    return TodoStorage(data_dir=tmp_path)
```

Fixtures provide reusable test setup.

## Test Error Cases

Don't just test the happy path:
- Empty titles
- Non-existent IDs
- Corrupted files
- Invalid filters

---

# Common Issues & Solutions

## Issue: Import Errors

**Problem:** `ModuleNotFoundError: No module named 'todo_app'`

**Solution:** Run commands with `uv run`:
```bash
uv run pytest
uv run ./todo list
```

## Issue: File Permissions

**Problem:** Can't read/write todos file

**Solution:** Check file permissions:
```bash
ls -la ~/.todo-app/
chmod 600 ~/.todo-app/todos.json
```

## Issue: Tests Failing

**Problem:** Tests fail but code seems correct

**Solution:**
1. Read the error message carefully
2. Check you're testing the right thing
3. Print values to debug: `print(f"Debug: {value}")`
4. Use `pytest -v -s` to see print statements

## Issue: JSON Decode Error

**Problem:** `JSONDecodeError: Expecting value`

**Solution:**
- Check JSON file is valid
- Handle empty/corrupted files in load()
- Delete and recreate: `rm ~/.todo-app/todos.json`

---

# Code Quality Tips

## Use Type Hints

```python
def create_todo(title: str, storage: Optional[TodoStorage] = None) -> Todo:
```

Type hints make code self-documenting and catch errors early.

## Write Docstrings

```python
def load(self) -> List[Todo]:
    """Load todos from JSON file.

    Returns:
        List of Todo objects (empty list if file doesn't exist)
    """
```

## Handle Errors Gracefully

```python
try:
    todo = commands.complete_todo(1)
except ValueError as e:
    console.print(f"[red]Error:[/red] {e}")
```

Never crash - always provide helpful error messages.

## Use Rich Formatting

```python
console.print("[green]✓[/green] Success!")
console.print("[red]✗ Error![/red]")
console.print("[yellow] Warning![/yellow]")
```

---

# Next Steps

After completing this tutorial, you'll have:

 A working CLI todo application
 Understanding of clean architecture
 Experience with TDD methodology
 Knowledge of Python best practices

## Keep Learning

- Read the Python docs on [dataclasses](https://docs.python.org/3/library/dataclasses.html)
- Explore [Typer documentation](https://typer.tiangolo.com/)
- Study [Rich formatting options](https://rich.readthedocs.io/)
- Practice more with [pytest](https://docs.pytest.org/)

## Share Your Work

- Commit your code to GitHub
- Add screenshots to your README
- Write about what you learned
- Help others who are learning

---

# Reference: Complete Solution

The complete, working solution is available in the `_solution/` directory. Use it as a reference if you get stuck, but try to solve problems yourself first!

Compare your implementation:
```bash
diff todo_app/models.py _solution/todo_app/models.py
```

Run the solution:
```bash
cp -r _solution/todo_app/* todo_app/
cp -r _solution/tests/* tests/
uv run pytest
./todo --help
```

---

# Getting Help

If you're stuck:

1. **Read the error message** - It usually tells you what's wrong
2. **Check the hints** - Each function has implementation hints
3. **Look at the tests** - Tests show how functions should work
4. **Review the solution** - Compare with `_solution/` directory
5. **Ask for help** - Describe what you tried and what happened

Happy coding! 
