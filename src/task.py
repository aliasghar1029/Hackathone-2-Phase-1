"""
Module for the Task dataclass representing a todo task in the console application.

This module defines the Task dataclass with all necessary fields, validation,
and helper methods for managing tasks in the todo application.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    A dataclass representing a todo task in the console application.

    Attributes:
        id: Unique identifier for the task
        title: Task title (required)
        description: Task description (optional)
        completed: Completion status (default: False)
        priority: Task priority level (default: "medium")
        tags: List of tags associated with the task (default: empty list)
        due_date: Optional due date for the task (default: None)
        recurring: Recurring pattern for the task (default: empty string)
        created_at: Timestamp when the task was created (auto-generated)
        updated_at: Timestamp when the task was last updated (auto-generated)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
    priority: str = "medium"
    tags: list[str] = field(default_factory=list)
    due_date: Optional[datetime] = None
    recurring: str = ""
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        """
        Perform validation after the Task instance is initialized.

        Validates the title, priority, and recurring fields, and strips
        whitespace from the title.
        """
        # Strip whitespace from title
        self.title = self.title.strip()

        # Validate title is not empty or whitespace-only
        if not self.title:
            raise ValueError("Task title cannot be empty or whitespace-only")

        # Validate priority (case-insensitive, normalize to lowercase)
        if self.priority.lower() not in ["high", "medium", "low"]:
            raise ValueError(f"Priority must be one of 'high', 'medium', or 'low', got '{self.priority}'")
        self.priority = self.priority.lower()

        # Validate recurring (case-insensitive, normalize to lowercase)
        if self.recurring.lower() not in ["", "daily", "weekly", "monthly"]:
            raise ValueError(f"Recurring must be one of '', 'daily', 'weekly', or 'monthly', got '{self.recurring}'")
        self.recurring = self.recurring.lower()

    def is_overdue(self) -> bool:
        """
        Check if the task is overdue.

        Returns:
            True if the task is incomplete and has a due date in the past,
            False otherwise.
        """
        if self.completed or self.due_date is None:
            return False
        return self.due_date < datetime.now()

    def days_until_due(self) -> Optional[int]:
        """
        Calculate the number of days until the task is due.

        Returns:
            Number of days until the due date (positive if in future,
            negative if overdue, 0 if due today), or None if no due date.
        """
        if self.due_date is None:
            return None
        delta = self.due_date.date() - datetime.now().date()
        return delta.days

    def priority_value(self) -> int:
        """
        Get the numeric value of the priority for sorting.

        Returns:
            3 for 'high', 2 for 'medium', 1 for 'low'.
        """
        priority_map = {
            "high": 3,
            "medium": 2,
            "low": 1
        }
        return priority_map.get(self.priority, 2)  # Default to medium if somehow invalid

    def update_timestamp(self) -> None:
        """
        Update the updated_at timestamp to the current time.
        """
        self.updated_at = datetime.now()

    def matches_keyword(self, keyword: str) -> bool:
        """
        Check if the keyword appears in the title, description, or tags.

        Args:
            keyword: The keyword to search for (case-insensitive)

        Returns:
            True if the keyword is found in title, description, or tags, False otherwise.
        """
        keyword_lower = keyword.lower()
        # Check title
        if keyword_lower in self.title.lower():
            return True
        # Check description
        if keyword_lower in self.description.lower():
            return True
        # Check tags (case-insensitive)
        if any(keyword_lower in tag.lower() for tag in self.tags):
            return True
        return False

    def has_tag(self, tag: str) -> bool:
        """
        Check if the task has a specific tag (case-insensitive).

        Args:
            tag: The tag to check for

        Returns:
            True if the task has the tag, False otherwise.
        """
        tag_lower = tag.lower()
        return any(tag_lower == existing_tag.lower() for existing_tag in self.tags)

    def status_symbol(self) -> str:
        """
        Get the symbol representing the task's completion status.

        Returns:
            "✓" if completed, "○" if not completed.
        """
        return "✓" if self.completed else "○"

    def priority_color(self) -> str:
        """
        Get the Rich color string for the task's priority.

        Returns:
            "red" for high priority, "yellow" for medium, "green" for low.
        """
        color_map = {
            "high": "red",
            "medium": "yellow",
            "low": "green"
        }
        return color_map.get(self.priority, "white")  # Default to white if somehow invalid

    def format_due_date(self) -> str:
        """
        Format the due date for display.

        Returns:
            Formatted date string (YYYY-MM-DD) if due date exists,
            "No due date" otherwise.
        """
        if self.due_date is None:
            return "No due date"
        return self.due_date.strftime("%Y-%m-%d")

    def format_tags(self) -> str:
        """
        Format the tags for display.

        Returns:
            Comma-separated string of tags, or empty string if no tags.
        """
        if not self.tags:
            return ""
        return ", ".join(self.tags)

    def __str__(self) -> str:
        """
        Get a string representation of the task for debugging.

        Returns:
            Formatted string with task details.
        """
        return f"Task(id={self.id}, title='{self.title}', completed={self.completed}, " \
               f"priority={self.priority}, tags={self.tags}, due_date={self.format_due_date()})"