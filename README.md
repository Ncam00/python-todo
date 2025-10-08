# Python Todo App - Programming Challenge

A hands-on Python programming tutorial where you'll build a complete command-line todo application from scratch.

## What You'll Build

A fully functional CLI todo application with:
- Create, list, complete, and delete todos
- Beautiful formatted output with Rich tables
- Persistent JSON storage
- Comprehensive test coverage
- Clean architecture

```bash
$ ./todo create "Buy groceries"
✓ Created todo #1: "Buy groceries"

$ ./todo list
┏━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┓
┃ ID   ┃ Status   ┃ Created          ┃ Task          ┃
┡━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━┩
│ 1    │ [ ]      │ 2025-10-06 12:08 │ Buy groceries │
└──────┴──────────┴──────────────────┴───────────────┘
```

## Learning Objectives

Through this tutorial, you'll learn:
- **Python Fundamentals**: Dataclasses, type hints, error handling
- **File I/O**: Reading and writing JSON files
- **CLI Development**: Building command-line interfaces with Typer
- **Testing**: Test-Driven Development (TDD) with pytest
- **Architecture**: Clean layered design patterns
- **Best Practices**: Code quality, validation, user experience

## Quick Start

### Prerequisites

- Python 3.10+
- `uv` package manager ([install here](https://docs.astral.sh/uv/))
- Basic Python knowledge
- Text editor or IDE

### Setup

1. **Clone or download this repository**

2. **Install dependencies:**
   ```bash
   uv sync
   ```

3. **Start the tutorial:**
   Open `TUTORIAL.md` and follow along step-by-step!

## Tutorial Structure

The tutorial is divided into 6 parts:

1. **Part 1: Data Model** (`models.py`) - Learn dataclasses, validation, serialization
2. **Part 2: Storage Layer** (`storage.py`) - Implement JSON file I/O
3. **Part 3: Business Logic** (`commands.py`) - Build core functionality
4. **Part 4: CLI Interface** (`cli.py`) - Create command-line interface
5. **Part 5: Make It Executable** - Package as a runnable script
6. **Part 6: Testing** - Write comprehensive tests

Each part includes:
- Clear explanations
- Code examples
- Hands-on exercises
- Tests to verify your work

## Project Structure

```
python-todo/
├── TUTORIAL.md         # Step-by-step guide (START HERE!)
├── README.md           # This file
├── todo                # Executable script
├── todo_app/           # Application code (you'll implement this)
│   ├── models.py       # Todo data model
│   ├── storage.py      # JSON persistence
│   ├── commands.py     # Business logic
│   └── cli.py          # CLI interface
├── tests/              # Test suite (you'll write these)
│   ├── test_models.py
│   ├── test_storage.py
│   ├── test_commands.py
│   └── test_cli.py
└── _solution/          # Complete reference implementation
```

## How to Use This Tutorial

### Option 1: Step-by-Step Learning (Recommended)

1. Open `TUTORIAL.md`
2. Follow the parts in order
3. Write code as instructed
4. Run tests to verify: `uv run pytest`
5. Refer to `_solution/` if you get stuck

### Option 2: Test-Driven Approach

1. Read `TUTORIAL.md` for context
2. Implement tests in `tests/` first
3. Write code to make tests pass
4. Refactor and improve

### Option 3: Self-Directed

1. Read the tutorial overview
2. Implement features in your own way
3. Compare with `_solution/` when done

## Testing Your Work

Run tests at any time:

```bash
# Run all tests
uv run pytest

# Run specific test file
uv run pytest tests/test_models.py -v

# Run with coverage
uv run pytest --cov=todo_app --cov-report=term-missing
```

**Goal:** Achieve 90%+ test coverage!

## Getting Help

**If you're stuck:**

1. Read the error message carefully
2. Check the hints in function docstrings
3. Look at test files for examples
4. Compare with `_solution/` directory
5. Review the tutorial section again

**Common issues are covered in TUTORIAL.md under "Common Issues & Solutions"**

## Challenges & Extensions

Completed the basic app? Try these extensions:

- Add due dates and overdue warnings
- Implement tags/categories
- Add priority levels (High/Medium/Low)
- Create a search function
- Archive completed todos
- Export to CSV/Markdown
- Add custom color themes

See `TUTORIAL.md` for detailed challenge descriptions.

## What's Included

### Skeleton Code
The `todo_app/` directory contains:
- File structure and imports
- Function signatures and type hints
- Detailed TODO comments with hints
- No implementation (that's your job!)

### Test Templates
The `tests/` directory contains:
- Test file structure
- Test function names and docstrings
- Hints for what to test
- No test implementations (you'll write these!)

### Complete Solution
The `_solution/` directory contains:
- Fully implemented code
- All tests passing
- 98% code coverage
- Use as reference, not a crutch!

## Technologies Used

- **Python 3.12+** - Modern Python features
- **uv** - Fast Python package manager
- **Typer** - CLI framework with type hints
- **Rich** - Beautiful terminal formatting
- **pytest** - Testing framework
- **dataclasses** - Clean data modeling

## Example Output

```bash
$ ./todo create "Learn Python"
✓ Created todo #1: "Learn Python"

$ ./todo create "Build todo app"
✓ Created todo #2: "Build todo app"

$ ./todo list
┏━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓
┃ ID   ┃ Status   ┃ Created          ┃ Task           ┃
┡━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩
│ 1    │ [ ]      │ 2025-10-06 12:00 │ Learn Python   │
│ 2    │ [ ]      │ 2025-10-06 12:01 │ Build todo app │
└──────┴──────────┴──────────────────┴────────────────┘

$ ./todo complete 1
✓ Completed todo #1: "Learn Python"

$ ./todo list --pending
┏━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓
┃ ID   ┃ Status   ┃ Created          ┃ Task           ┃
┡━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩
│ 2    │ [ ]      │ 2025-10-06 12:01 │ Build todo app │
└──────┴──────────┴──────────────────┴────────────────┘

$ ./todo show 1
Todo #1
Title: Learn Python
Status: Completed
Created: 2025-10-06 12:00:15
Completed: 2025-10-06 12:02:30
```

## Success Criteria

You'll know you've succeeded when:

- All commands work: create, list, complete, delete, show, clear
- Data persists between sessions
- All tests pass: `uv run pytest`
- Code coverage ≥ 90%
- The app has a great user experience

## Contributing

This is a learning project! If you find issues or have improvements:

1. Complete the tutorial first
2. Note what could be clearer
3. Suggest improvements
4. Share what you learned!

## License

Educational project for AI Coding Essentials (AICE).

---

## Ready to Start?

**Open `TUTORIAL.md` and begin your journey!**

Questions? Check the tutorial's "Getting Help" section.

Happy coding!
