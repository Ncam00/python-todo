"""Business logic for todo operations."""

from datetime import datetime
from typing import List, Optional
from todo_app.models import Todo
from todo_app.storage import TodoStorage


def _get_storage(storage: Optional[TodoStorage] = None) -> TodoStorage:
    """Get storage instance, creating default if needed.

    Args:
        storage: Optional TodoStorage instance

    Returns:
        TodoStorage instance
    """
    return storage if storage is not None else TodoStorage()


def create_todo(title: str, storage: Optional[TodoStorage] = None) -> Todo:
    """Create a new todo item.

    Args:
        title: Description of the todo task
        storage: TodoStorage instance (creates default if None)

    Returns:
        Created Todo object

    Raises:
        ValueError: If title is invalid
    """
    storage = _get_storage(storage)

    # Get next ID
    next_id = storage.get_next_id()

    # Create todo (validation happens in Todo.__post_init__)
    todo = Todo(id=next_id, title=title, created_at=datetime.now())

    # Load existing todos and append new one
    todos = storage.load()
    todos.append(todo)

    # Save all todos
    storage.save(todos)

    return todo


def list_todos(
    filter_status: Optional[str] = None, storage: Optional[TodoStorage] = None
) -> List[Todo]:
    """List all todos with optional filtering.

    Args:
        filter_status: Filter by "pending", "completed", or None for all
        storage: TodoStorage instance (creates default if None)

    Returns:
        List of Todo objects matching the filter

    Raises:
        ValueError: If filter_status is invalid
    """
    storage = _get_storage(storage)
    _validate_filter(filter_status)

    # Load all todos
    todos = storage.load()

    # Apply filter
    return _apply_filter(todos, filter_status)


def complete_todo(todo_id: int, storage: Optional[TodoStorage] = None) -> Todo:
    """Mark a todo as completed.

    Args:
        todo_id: ID of the todo to complete
        storage: TodoStorage instance (creates default if None)

    Returns:
        Completed Todo object

    Raises:
        ValueError: If todo with given ID not found
    """
    storage = _get_storage(storage)

    # Load todos
    todos = storage.load()

    # Find todo by ID
    todo = _find_todo_by_id(todos, todo_id)

    # Mark as completed
    todo.completed = True
    todo.completed_at = datetime.now()

    # Save updated todos
    storage.save(todos)

    return todo


def delete_todo(todo_id: int, storage: Optional[TodoStorage] = None) -> bool:
    """Delete a todo item.

    Args:
        todo_id: ID of the todo to delete
        storage: TodoStorage instance (creates default if None)

    Returns:
        True if deletion was successful

    Raises:
        ValueError: If todo with given ID not found
    """
    storage = _get_storage(storage)

    # Load todos
    todos = storage.load()

    # Find and remove todo
    todo = _find_todo_by_id(todos, todo_id)
    todos.remove(todo)

    # Save updated todos
    storage.save(todos)

    return True


def show_todo(todo_id: int, storage: Optional[TodoStorage] = None) -> Todo:
    """Show details of a specific todo.

    Args:
        todo_id: ID of the todo to show
        storage: TodoStorage instance (creates default if None)

    Returns:
        Todo object with given ID

    Raises:
        ValueError: If todo with given ID not found
    """
    storage = _get_storage(storage)

    # Load todos
    todos = storage.load()

    # Find and return todo
    return _find_todo_by_id(todos, todo_id)


def clear_completed(storage: Optional[TodoStorage] = None) -> int:
    """Remove all completed todos.

    Args:
        storage: TodoStorage instance (creates default if None)

    Returns:
        Number of todos that were removed
    """
    storage = _get_storage(storage)

    # Load todos
    todos = storage.load()

    # Count and filter completed todos
    completed_count = sum(1 for todo in todos if todo.completed)
    pending_todos = [todo for todo in todos if not todo.completed]

    # Save only pending todos
    storage.save(pending_todos)

    return completed_count


def _find_todo_by_id(todos: List[Todo], todo_id: int) -> Todo:
    """Find a todo by its ID.

    Args:
        todos: List of todos to search
        todo_id: ID to find

    Returns:
        Todo with matching ID

    Raises:
        ValueError: If todo not found
    """
    for todo in todos:
        if todo.id == todo_id:
            return todo

    raise ValueError(f"Todo with ID {todo_id} not found")


def _validate_filter(filter_status: Optional[str]) -> None:
    """Validate filter status value.

    Args:
        filter_status: Filter value to validate

    Raises:
        ValueError: If filter is invalid
    """
    valid_filters = [None, "pending", "completed"]
    if filter_status not in valid_filters:
        raise ValueError(f"Invalid filter: {filter_status}")


def _apply_filter(todos: List[Todo], filter_status: Optional[str]) -> List[Todo]:
    """Apply filter to list of todos.

    Args:
        todos: List of todos to filter
        filter_status: Filter to apply ("pending", "completed", or None)

    Returns:
        Filtered list of todos
    """
    if filter_status == "pending":
        return [todo for todo in todos if not todo.completed]
    elif filter_status == "completed":
        return [todo for todo in todos if todo.completed]
    else:
        return todos
