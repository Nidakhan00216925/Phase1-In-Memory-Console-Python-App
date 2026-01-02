# src/domain/task.py

from dataclasses import dataclass, field
from enum import Enum, auto

class TaskStatus(Enum):
    INCOMPLETE = auto()
    COMPLETE = auto()

@dataclass(eq=True, frozen=True)
class Task:
    id: int
    description: str
    status: TaskStatus = field(default=TaskStatus.INCOMPLETE, compare=False)

    def __post_init__(self):
        if not self.description or self.description.strip() == "":
            raise ValueError("Task description cannot be empty.")
        # Ensure description is stripped of leading/trailing whitespace
        # Since frozen=True, we use object.__setattr__
        object.__setattr__(self, 'description', self.description.strip())

    def __repr__(self) -> str:
        status_char = "✓" if self.status == TaskStatus.COMPLETE else " "
        return f"[{status_char}] {self.id}: {self.description}"

    def mark_complete(self) -> 'Task':
        """Returns a new Task instance with status set to COMPLETE."""
        if self.status == TaskStatus.COMPLETE:
            return self
        return Task(id=self.id, description=self.description, status=TaskStatus.COMPLETE)

    def update_description(self, new_description: str) -> 'Task':
        """Returns a new Task instance with updated description."""
        if not new_description or new_description.strip() == "":
            raise ValueError("Task description cannot be empty.")
        new_description_stripped = new_description.strip()
        if self.description == new_description_stripped:
            return self
        return Task(id=self.id, description=new_description_stripped, status=self.status)
