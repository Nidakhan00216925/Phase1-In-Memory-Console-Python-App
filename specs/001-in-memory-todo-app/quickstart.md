# Quickstart Guide: In-Memory Python Console Todo Application (Phase I)

**Date**: 2026-01-02

This guide provides basic instructions to get the In-Memory Python Console Todo Application up and running and how to interact with its core features.

## Prerequisites

*   Python 3.13 or later installed on your system.
*   UV for environment and dependency management (recommended).

## Setup

1.  **Clone the repository** (if not already done):
    ```bash
    git clone <repository-url>
    cd <repository-name>
    ```

2.  **Create and activate a virtual environment** (using UV, recommended):
    ```bash
    uv venv
    uv pip install -e .  # Assuming a pyproject.toml will be set up
    ```
    (Alternatively, using `venv` and `pip`):
    ```bash
    python -m venv .venv
    ./.venv/Scripts/activate # On Windows
    source ./.venv/bin/activate # On macOS/Linux
    pip install -e .
    ```

## Running the Application

The application is a console-based tool. Once setup is complete, you will run it directly from your terminal.

```bash
todo # Or 'python -m in_memory_todo_app' if 'todo' is not directly available in PATH
```

## Basic Usage

The application supports the following core operations:

1.  **Add a new todo task**:
    ```bash
    # Example: todo add "Buy groceries"
    ```
    (Expected output: Confirmation message, e.g., "Task 'Buy groceries' added with ID 1.")

2.  **View all existing tasks**:
    ```bash
    # Example: todo list
    ```
    (Expected output: A list of tasks with their IDs, descriptions, and completion status.)

3.  **Update an existing task**:
    ```bash
    # Example: todo update 1 "Buy organic groceries"
    ```
    (Expected output: Confirmation message, e.g., "Task ID 1 updated to 'Buy organic groceries'.")

4.  **Delete a task**:
    ```bash
    # Example: todo delete 1
    ```
    (Expected output: Confirmation message, e.g., "Task ID 1 deleted.")

5.  **Mark a task as complete**:
    ```bash
    # Example: todo complete 1
    ```
    (Expected output: Confirmation message, e.g., "Task ID 1 marked as complete.")

## Important Notes

*   **In-Memory Only**: All tasks are stored in memory and will be lost when the application is closed.
*   **No Persistence**: Data does not persist across runs. Each time you start the application, the task list will be empty.

## Next Steps

Refer to `plan.md` for the technical implementation details.
