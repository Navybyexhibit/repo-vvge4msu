"""Task model for project management."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import List, Optional


class Priority(Enum):
    """Task priority levels."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class Status(Enum):
    """Task status values."""

    TODO = "todo"
    IN_PROGRESS = "in_progress"
    IN_REVIEW = "in_review"
    DONE = "done"
    CANCELLED = "cancelled"


@dataclass
class Task:
    """Represents a task in a project."""

    title: str
    description: str = ""
    priority: Priority = Priority.MEDIUM
    status: Status = Status.TODO
    assignee: Optional[str] = None
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    due_date: Optional[datetime] = None

    def assign(self, username: str) -> None:
        """Assign the task to a user."""
        if not username or not username.strip():
            raise ValueError("username cannot be empty")
        self.assignee = username
        self._touch()

    def unassign(self) -> None:
        """Remove assignment."""
        self.assignee = None
        self._touch()

    def set_status(self, status: Status) -> None:
        """Update task status."""
        self.status = status
        self._touch()

    def set_priority(self, priority: Priority) -> None:
        """Update task priority."""
        self.priority = priority
        self._touch()

    def add_tag(self, tag: str) -> None:
        """Add a tag to the task."""
        if not tag or not tag.strip():
            raise ValueError("tag cannot be empty")
        if tag not in self.tags:
            self.tags.append(tag)
            self._touch()

    def remove_tag(self, tag: str) -> bool:
        """Remove a tag. Returns True if removed."""
        if tag in self.tags:
            self.tags.remove(tag)
            self._touch()
            return True
        return False

    def is_overdue(self) -> bool:
        """Check if the task is past its due date."""
        if self.due_date is None:
            return False
        if self.status == Status.DONE or self.status == Status.CANCELLED:
            return False
        return datetime.now() > self.due_date

    def _touch(self) -> None:
        """Update the updated_at timestamp."""
        self.updated_at = datetime.now()

    @property
    def is_complete(self) -> bool:
        """Check if task is complete."""
        return self.status in (Status.DONE, Status.CANCELLED)

    def to_dict(self) -> dict:
        """Convert task to dictionary."""
        return {
            "title": self.title,
            "description": self.description,
            "priority": self.priority.value,
            "status": self.status.value,
            "assignee": self.assignee,
            "tags": self.tags,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
            "due_date": self.due_date.isoformat() if self.due_date else None,
        }


@dataclass
class TaskBoard:
    """A board containing multiple tasks."""

    name: str
    tasks: List[Task] = field(default_factory=list)

    def add_task(self, task: Task) -> None:
        """Add a task to the board."""
        self.tasks.append(task)

    def remove_task(self, title: str) -> bool:
        """Remove a task by title."""
        for i, task in enumerate(self.tasks):
            if task.title == title:
                self.tasks.pop(i)
                return True
        return False

    def get_tasks_by_status(self, status: Status) -> List[Task]:
        """Get all tasks with a specific status."""
        return [t for t in self.tasks if t.status == status]

    def get_tasks_by_priority(self, priority: Priority) -> List[Task]:
        """Get all tasks with a specific priority."""
        return [t for t in self.tasks if t.priority == priority]

    def get_tasks_by_assignee(self, username: str) -> List[Task]:
        """Get all tasks assigned to a user."""
        return [t for t in self.tasks if t.assignee == username]

    def get_overdue_tasks(self) -> List[Task]:
        """Get all overdue tasks."""
        return [t for t in self.tasks if t.is_overdue()]

    @property
    def completion_rate(self) -> float:
        """Calculate completion rate as percentage."""
        if not self.tasks:
            return 0.0
        done = sum(1 for t in self.tasks if t.is_complete)
        return (done / len(self.tasks)) * 100
