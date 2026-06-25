"""Unit tests for task model."""

from datetime import datetime, timedelta

import pytest

from src.models.task import Priority, Status, Task, TaskBoard


class TestTask:
    def setup_method(self):
        self.task = Task(title="Test task", description="A test task")

    def test_creation_defaults(self):
        assert self.task.title == "Test task"
        assert self.task.priority == Priority.MEDIUM
        assert self.task.status == Status.TODO
        assert self.task.assignee is None
        assert self.task.tags == []
        assert self.task.due_date is None

    def test_assign(self):
        self.task.assign("alice")
        assert self.task.assignee == "alice"

    def test_assign_empty_raises(self):
        with pytest.raises(ValueError, match="username cannot be empty"):
            self.task.assign("")

    def test_assign_whitespace_raises(self):
        with pytest.raises(ValueError, match="username cannot be empty"):
            self.task.assign("   ")

    def test_unassign(self):
        self.task.assign("alice")
        self.task.unassign()
        assert self.task.assignee is None

    def test_set_status(self):
        self.task.set_status(Status.IN_PROGRESS)
        assert self.task.status == Status.IN_PROGRESS

    def test_set_priority(self):
        self.task.set_priority(Priority.HIGH)
        assert self.task.priority == Priority.HIGH

    def test_add_tag(self):
        self.task.add_tag("urgent")
        assert "urgent" in self.task.tags

    def test_add_empty_tag_raises(self):
        with pytest.raises(ValueError, match="tag cannot be empty"):
            self.task.add_tag("")

    def test_add_whitespace_tag_raises(self):
        with pytest.raises(ValueError, match="tag cannot be empty"):
            self.task.add_tag("   ")

    def test_add_duplicate_tag(self):
        self.task.add_tag("urgent")
        self.task.add_tag("urgent")
        assert self.task.tags.count("urgent") == 1

    def test_remove_tag(self):
        self.task.add_tag("urgent")
        result = self.task.remove_tag("urgent")
        assert result is True
        assert "urgent" not in self.task.tags

    def test_remove_nonexistent_tag(self):
        result = self.task.remove_tag("nonexistent")
        assert result is False

    def test_is_overdue_no_due_date(self):
        assert self.task.is_overdue() is False

    def test_is_overdue_past_due(self):
        self.task.due_date = datetime.now() - timedelta(days=1)
        assert self.task.is_overdue() is True

    def test_is_overdue_future_due(self):
        self.task.due_date = datetime.now() + timedelta(days=1)
        assert self.task.is_overdue() is False

    def test_is_overdue_done_task(self):
        self.task.due_date = datetime.now() - timedelta(days=1)
        self.task.set_status(Status.DONE)
        assert self.task.is_overdue() is False

    def test_is_overdue_cancelled_task(self):
        self.task.due_date = datetime.now() - timedelta(days=1)
        self.task.set_status(Status.CANCELLED)
        assert self.task.is_overdue() is False

    def test_is_complete_done(self):
        self.task.set_status(Status.DONE)
        assert self.task.is_complete is True

    def test_is_complete_cancelled(self):
        self.task.set_status(Status.CANCELLED)
        assert self.task.is_complete is True

    def test_is_complete_in_progress(self):
        self.task.set_status(Status.IN_PROGRESS)
        assert self.task.is_complete is False

    def test_to_dict(self):
        self.task.assign("bob")
        self.task.add_tag("feature")
        d = self.task.to_dict()
        assert d["title"] == "Test task"
        assert d["assignee"] == "bob"
        assert d["tags"] == ["feature"]
        assert d["priority"] == "medium"
        assert d["status"] == "todo"
        assert d["due_date"] is None

    def test_to_dict_with_due_date(self):
        due = datetime(2025, 6, 15, 12, 0)
        self.task.due_date = due
        d = self.task.to_dict()
        assert d["due_date"] == due.isoformat()

    def test_updated_at_changes(self):
        original = self.task.updated_at
        self.task.assign("charlie")
        assert self.task.updated_at >= original


class TestTaskBoard:
    def setup_method(self):
        self.board = TaskBoard(name="Sprint 1")
        self.task1 = Task(title="Task 1", priority=Priority.HIGH)
        self.task2 = Task(title="Task 2", priority=Priority.LOW)
        self.task3 = Task(title="Task 3", priority=Priority.HIGH)

    def test_add_task(self):
        self.board.add_task(self.task1)
        assert len(self.board.tasks) == 1

    def test_remove_task(self):
        self.board.add_task(self.task1)
        result = self.board.remove_task("Task 1")
        assert result is True
        assert len(self.board.tasks) == 0

    def test_remove_nonexistent_task(self):
        result = self.board.remove_task("Nonexistent")
        assert result is False

    def test_get_tasks_by_status(self):
        self.task1.set_status(Status.IN_PROGRESS)
        self.board.add_task(self.task1)
        self.board.add_task(self.task2)
        result = self.board.get_tasks_by_status(Status.IN_PROGRESS)
        assert len(result) == 1
        assert result[0].title == "Task 1"

    def test_get_tasks_by_priority(self):
        self.board.add_task(self.task1)
        self.board.add_task(self.task2)
        self.board.add_task(self.task3)
        result = self.board.get_tasks_by_priority(Priority.HIGH)
        assert len(result) == 2

    def test_get_tasks_by_assignee(self):
        self.task1.assign("alice")
        self.task2.assign("bob")
        self.board.add_task(self.task1)
        self.board.add_task(self.task2)
        result = self.board.get_tasks_by_assignee("alice")
        assert len(result) == 1

    def test_get_overdue_tasks(self):
        self.task1.due_date = datetime.now() - timedelta(days=1)
        self.task2.due_date = datetime.now() + timedelta(days=1)
        self.board.add_task(self.task1)
        self.board.add_task(self.task2)
        result = self.board.get_overdue_tasks()
        assert len(result) == 1

    def test_completion_rate_empty(self):
        assert self.board.completion_rate == 0.0

    def test_completion_rate(self):
        self.task1.set_status(Status.DONE)
        self.board.add_task(self.task1)
        self.board.add_task(self.task2)
        assert self.board.completion_rate == 50.0
