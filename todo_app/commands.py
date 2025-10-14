"""Business logic for todo operations.

This module contains the core functionality for managing todos.
Each function handles a specific todo operation.
"""

from datetime import datetime
from typing import List, Optional
from todo_app.models import Todo
from todo_app.storage import TodoStorage


def create_todo(title: str, storage: Optional[TodoStorage] = None) -> Todo:
    """Create a new todo item.

    TODO: Implement this function:
    1. Create a TodoStorage instance if storage is None
    2. Get the next available ID using storage.get_next_id()
    3. Create a new Todo object with the id, title, and current datetime
    4. Load existing todos from storage
    5. Append the new todo to the list
    6. Save all todos back to storage
    7. Return the created todo

    Args:
        title: Description of the todo task
        storage: TodoStorage instance (optional, will create default if None)

    Returns:
        Created Todo object

    Raises:
        ValueError: If title is invalid (raised by Todo validation)
    """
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


def list_todos(
    filter_status: Optional[str] = None, storage: Optional[TodoStorage] = None
) -> List[Todo]:
    """List all todos with optional filtering.

    TODO: Implement this function:
    1. Create a TodoStorage instance if storage is None
    2. Validate filter_status is None, "pending", or "completed"
    3. Load all todos from storage
    4. Apply the filter:
       - If filter_status is "pending", return only non-completed todos
       - If filter_status is "completed", return only completed todos
       - If filter_status is None, return all todos
    5. Return the filtered list

    Args:
        filter_status: Filter by "pending", "completed", or None for all
        storage: TodoStorage instance (optional)

    Returns:
        List of Todo objects matching the filter

    Raises:
        ValueError: If filter_status is invalid
    """
    # Use provided storage or create default
    if storage is None:
        storage = TodoStorage()

    # Validate filter_status
    valid_filters = {None, "pending", "completed"}
    if filter_status not in valid_filters:
        raise ValueError(f"Invalid filter_status: {filter_status}. Must be one of: {valid_filters}")

    # Load all todos from storage
    todos = storage.load()

    # Apply the filter
    if filter_status == "pending":
        return [todo for todo in todos if not todo.completed]
    elif filter_status == "completed":
        return [todo for todo in todos if todo.completed]
    else:  # filter_status is None
        return todos


def complete_todo(todo_id: int, storage: Optional[TodoStorage] = None) -> Todo:
    """Mark a todo as completed.

    TODO: Implement this function:
    1. Create a TodoStorage instance if storage is None
    2. Load all todos from storage
    3. Find the todo with the matching ID (raise ValueError if not found)
    4. Set todo.completed = True
    5. Set todo.completed_at = datetime.now()
    6. Save the updated todos back to storage
    7. Return the completed todo

    Args:
        todo_id: ID of the todo to complete
        storage: TodoStorage instance (optional)

    Returns:
        Completed Todo object

    Raises:
        ValueError: If todo with given ID not found
    """
    # Use provided storage or create default
    if storage is None:
        storage = TodoStorage()

    # Load all todos from storage
    todos = storage.load()

    # Find the todo with the matching ID
    todo_to_complete = None
    for todo in todos:
        if todo.id == todo_id:
            todo_to_complete = todo
            break

    if todo_to_complete is None:
        raise ValueError(f"Todo with ID {todo_id} not found")

    # Mark as completed
    todo_to_complete.completed = True
    todo_to_complete.completed_at = datetime.now()

    # Save the updated todos back to storage
    storage.save(todos)

    return todo_to_complete


def delete_todo(todo_id: int, storage: Optional[TodoStorage] = None) -> bool:
    """Delete a todo item.

    TODO: Implement this function:
    1. Create a TodoStorage instance if storage is None
    2. Load all todos from storage
    3. Find the todo with the matching ID (raise ValueError if not found)
    4. Remove the todo from the list
    5. Save the updated todos back to storage
    6. Return True

    Args:
        todo_id: ID of the todo to delete
        storage: TodoStorage instance (optional)

    Returns:
        True if deletion was successful

    Raises:
        ValueError: If todo with given ID not found
    """
    # Use provided storage or create default
    if storage is None:
        storage = TodoStorage()

    # Load all todos from storage
    todos = storage.load()

    # Find the todo with the matching ID
    todo_to_delete = None
    for todo in todos:
        if todo.id == todo_id:
            todo_to_delete = todo
            break

    if todo_to_delete is None:
        raise ValueError(f"Todo with ID {todo_id} not found")

    # Remove the todo from the list
    todos.remove(todo_to_delete)

    # Save the updated todos back to storage
    storage.save(todos)

    return True


def show_todo(todo_id: int, storage: Optional[TodoStorage] = None) -> Todo:
    """Show details of a specific todo.

    TODO: Implement this function:
    1. Create a TodoStorage instance if storage is None
    2. Load all todos from storage
    3. Find and return the todo with the matching ID
    4. Raise ValueError if not found

    Args:
        todo_id: ID of the todo to show
        storage: TodoStorage instance (optional)

    Returns:
        Todo object with given ID

    Raises:
        ValueError: If todo with given ID not found
    """
    # Use provided storage or create default
    if storage is None:
        storage = TodoStorage()

    # Load all todos from storage
    todos = storage.load()

    # Find and return the todo with the matching ID
    for todo in todos:
        if todo.id == todo_id:
            return todo

    # Raise ValueError if not found
    raise ValueError(f"Todo with ID {todo_id} not found")


def clear_completed(storage: Optional[TodoStorage] = None) -> int:
    """Remove all completed todos.

    TODO: Implement this function:
    1. Create a TodoStorage instance if storage is None
    2. Load all todos from storage
    3. Count how many todos are completed
    4. Filter to keep only pending (non-completed) todos
    5. Save the filtered list back to storage
    6. Return the count of removed todos

    Args:
        storage: TodoStorage instance (optional)

    Returns:
        Number of todos that were removed
    """
    # Use provided storage or create default
    if storage is None:
        storage = TodoStorage()

    # Load all todos from storage
    todos = storage.load()

    # Count how many todos are completed
    completed_count = sum(1 for todo in todos if todo.completed)

    # Filter to keep only pending (non-completed) todos
    pending_todos = [todo for todo in todos if not todo.completed]

    # Save the filtered list back to storage
    storage.save(pending_todos)

    # Return the count of removed todos
    return completed_count
