# src/cli/display.py

from typing import List
from src.domain.task import Task, TaskStatus

def display_task(task: Task) -> str:
    status_char = "✓" if task.status == TaskStatus.COMPLETE else " "
    return f"[{status_char}] {task.id}: {task.description}"

def display_tasks_list(tasks: List[Task]):
    if not tasks:
        print("No tasks found.")
        return

    print("--- Your Todo List ---")
    for task in tasks:
        print(display_task(task))
    print("----------------------")

def display_message(message: str):
    print(message)

def display_error(error_message: str):
    print(f"Error: {error_message}")
