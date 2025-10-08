# Todo CLI Application

A simple, elegant command-line todo application built with Python and Typer. Manage your tasks directly from the terminal with an intuitive interface.

## Features

- Create, list, complete, and delete todos
- Filter todos by status (pending/completed)
- View detailed information about specific todos
- Clear all completed todos
- Persistent storage using JSON
- Beautiful formatted output with rich tables
- 98% test coverage

## Requirements

- Python 3.12+
- uv (Python package manager)

## Installation

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd python-todo
   ```

2. Install dependencies using uv:
   ```bash
   uv sync
   ```

3. Make the todo script executable:
   ```bash
   chmod +x todo
   ```

## Usage

### Create a todo

```bash
./todo create "Buy groceries"
./todo create "Write documentation"
```

### List todos

```bash
# List all todos
./todo list

# List only pending todos
./todo list --pending

# List only completed todos
./todo list --completed
```

### Complete todos

```bash
# Complete a single todo
./todo complete 1

# Complete multiple todos
./todo complete 1 2 3
```

### Show todo details

```bash
./todo show 1
```

### Delete todos

```bash
# Delete a single todo
./todo delete 1

# Delete multiple todos
./todo delete 1 2 3
```

### Clear completed todos

```bash
./todo clear
```

### Help

```bash
# Get general help
./todo --help

# Get help for a specific command
./todo create --help
```

## Development

### Running Tests

Run the full test suite:

```bash
uv run pytest
```

Run tests with coverage:

```bash
uv run pytest --cov=todo_app --cov-report=term-missing
```

Current test coverage: **98%**

### Code Quality

Format code with ruff:

```bash
uv run ruff format .
```

Lint code:

```bash
uv run ruff check .
```

## Architecture

The application follows clean architecture principles with clear separation of concerns:

```
python-todo/
├── todo                    # Executable entry point
├── todo_app/              # Main application package
│   ├── models.py          # Data models (Todo class)
│   ├── storage.py         # JSON file persistence
│   ├── commands.py        # Business logic
│   └── cli.py             # CLI interface (Typer)
└── tests/                 # Comprehensive test suite
    ├── test_models.py
    ├── test_storage.py
    ├── test_commands.py
    └── test_cli.py
```

### Data Storage

Todos are stored in a JSON file at `~/.todo-app/todos.json`. The file is created automatically on first use with appropriate permissions (owner read/write only).

## TDD Methodology

This project was built using strict Test-Driven Development (TDD) with RED-GREEN-REFACTOR cycles:

1. **RED**: Write failing tests first
2. **GREEN**: Implement minimal code to pass tests
3. **REFACTOR**: Improve code quality while keeping tests green

All phases are documented with test output logs in `_ai/tasks/cli-todo-app-implementation/tdd-evidence/`

## License

This project was created as an educational example for AI Coding Essentials.

## Example Session

```bash
# Create some todos
$ ./todo create "Buy groceries"
✓ Created todo #1: "Buy groceries"

$ ./todo create "Write documentation"
✓ Created todo #2: "Write documentation"

$ ./todo create "Review pull request"
✓ Created todo #3: "Review pull request"

# List all todos
$ ./todo list
┏━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃ ID   ┃ Status   ┃ Created          ┃ Task                ┃
┡━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ 1    │ [ ]      │ 2025-10-06 12:08 │ Buy groceries       │
│ 2    │ [ ]      │ 2025-10-06 12:08 │ Write documentation │
│ 3    │ [ ]      │ 2025-10-06 12:08 │ Review pull request │
└──────┴──────────┴──────────────────┴─────────────────────┘

# Complete a todo
$ ./todo complete 1
✓ Completed todo #1: "Buy groceries"

# List only pending todos
$ ./todo list --pending
┏━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃ ID   ┃ Status   ┃ Created          ┃ Task                ┃
┡━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ 2    │ [ ]      │ 2025-10-06 12:08 │ Write documentation │
│ 3    │ [ ]      │ 2025-10-06 12:08 │ Review pull request │
└──────┴──────────┴──────────────────┴─────────────────────┘

# Show details
$ ./todo show 1
Todo #1
Title: Buy groceries
Status: Completed
Created: 2025-10-06 12:08:46
Completed: 2025-10-06 12:08:59

# Clear completed todos
$ ./todo clear
✓ Cleared 1 completed todo(s)
```
