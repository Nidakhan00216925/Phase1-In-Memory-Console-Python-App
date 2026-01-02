# src/services/todo_service.py

from typing import List, Optional
from src.domain.task import Task, TaskStatus

class TodoService:
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id = 1

    def _get_next_id(self) -> int:
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def add_task(self, description: str) -> Task:
        new_id = self._get_next_id()
        task = Task(id=new_id, description=description)
        self._tasks.append(task)
        return task

    def list_tasks(self) -> List[Task]:
        return sorted(self._tasks, key=lambda t: t.id)

    def update_task(self, task_id: int, new_description: str) -> Optional[Task]:
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                try:
                    updated_task = task.update_description(new_description)
                    self._tasks[i] = updated_task
                    return updated_task
                except ValueError:
                    return None # Description was empty or invalid
        return None

    def mark_complete(self, task_id: int) -> Optional[Task]:
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                completed_task = task.mark_complete()
                self._tasks[i] = completed_task
                return completed_task
        return None

    def delete_task(self, task_id: int) -> bool:
        initial_count = len(self._tasks)
        self._tasks = [task for task in self._tasks if task.id != task_id]
        return len(self._tasks) < initial_count
