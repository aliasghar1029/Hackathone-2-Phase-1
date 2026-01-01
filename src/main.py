"""
Module for the TodoApp class representing the main application logic.

This module defines the TodoApp class which manages tasks, provides CRUD operations,
and implements the core functionality of the todo application.
"""

from task import Task
from datetime import datetime, timedelta
from typing import Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt
from rich import print as rprint


class TodoApp:
    """
    Main application class for managing tasks in the todo application.

    The TodoApp class handles all task-related operations including creating,
    reading, updating, deleting, searching, filtering, and sorting tasks.
    It also manages the user interface components using Rich library.
    """
    def __init__(self):
        """Initialize the TodoApp with empty task list and starting ID."""
        self.tasks: list[Task] = []
        self.next_id: int = 1
        self.console = Console()

    def _get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Find and return a task by its ID.

        Args:
            task_id: The ID of the task to find

        Returns:
            The Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def add_task(
        self,
        title: str,
        description: str = "",
        priority: str = "medium",
        tags: Optional[list[str]] = None,
        due_date: Optional[datetime] = None,
        recurring: str = ""
    ) -> Task:
        """
        Create and add a new task to the task list.

        Args:
            title: Task title (required)
            description: Task description (optional, default "")
            priority: Task priority level (optional, default "medium")
            tags: List of tags for the task (optional, default None becomes [])
            due_date: Due date for the task (optional, default None)
            recurring: Recurring pattern for the task (optional, default "")

        Returns:
            The newly created Task object

        Raises:
            ValueError: If validation fails (invalid priority, recurring pattern, or empty title)
        """
        # If tags is None, set to empty list
        if tags is None:
            tags = []

        # Validate priority (case-insensitive, normalize to lowercase)
        priority_lower = priority.lower()
        if priority_lower not in ["high", "medium", "low"]:
            raise ValueError(f"Priority must be one of 'high', 'medium', or 'low', got '{priority}'")
        priority = priority_lower

        # Validate recurring (case-insensitive, normalize)
        recurring_lower = recurring.lower()
        if recurring_lower not in ["", "daily", "weekly", "monthly"]:
            raise ValueError(f"Recurring must be one of '', 'daily', 'weekly', or 'monthly', got '{recurring}'")
        recurring = recurring_lower

        # Validate title not empty
        if not title.strip():
            raise ValueError("Task title cannot be empty or whitespace-only")

        # Create Task object with id = self.next_id
        task = Task(
            id=self.next_id,
            title=title,
            description=description,
            priority=priority,
            tags=tags,
            due_date=due_date,
            recurring=recurring
        )

        # Increment self.next_id by 1
        self.next_id += 1

        # Append task to self.tasks
        self.tasks.append(task)

        # Return the created task
        return task

    def display_tasks_table(self, tasks: list[Task]) -> None:
        """
        Display tasks in a Rich table format.

        Args:
            tasks: List of Task objects to display
        """
        if not tasks:
            self.console.print(Panel("No tasks yet! Add one to get started.", style="green"))
            return

        table = Table(title="Your Tasks")

        # Add columns
        table.add_column("ID", style="cyan", justify="right")
        table.add_column("Title", style="bold", max_width=40)
        table.add_column("Status", justify="center")
        table.add_column("Priority", justify="center")
        table.add_column("Tags", style="italic")
        table.add_column("Due Date", justify="center")
        table.add_column("Overdue", justify="center")

        # Add rows for each task
        for task in tasks:
            status = task.status_symbol()

            # Capitalize priority and apply color style based on priority
            priority_cap = task.priority.capitalize()
            priority_style = task.priority_color()

            tags = task.format_tags() or "-"
            due = task.format_due_date()

            # Determine overdue status
            overdue = "⚠️ Yes" if task.is_overdue() and not task.completed else "-"
            overdue_style = "bold red" if task.is_overdue() and not task.completed else None

            # Determine row style (dim if completed)
            row_style = "dim" if task.completed else None

            table.add_row(
                str(task.id),
                task.title,
                status,
                priority_cap,
                tags,
                due,
                overdue,
                style=row_style
            )

        self.console.print(table)

    def list_tasks(self) -> None:
        """
        Display all tasks in the task list using the display_tasks_table method.
        This is a temporary method for testing purposes.
        """
        self.display_tasks_table(self.tasks)

    def toggle_complete(self, task_id: int) -> Task:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            The updated Task object

        Raises:
            ValueError: If the task is not found
        """
        task = self._get_task_by_id(task_id)
        if task is None:
            raise ValueError("Task not found")

        # Toggle the completion status
        task.completed = not task.completed

        # If task is newly completed and has a recurring pattern, create a new instance
        if task.completed and task.recurring != "":
            self.create_recurring_instance(task)

        # Update the timestamp
        task.update_timestamp()

        return task

    def create_recurring_instance(self, original_task: Task) -> Task:
        """
        Create a new recurring instance of a task.

        Args:
            original_task: The original task to create a recurring instance of

        Returns:
            The newly created recurring Task object
        """
        # Calculate new due date based on the recurring pattern
        new_due_date = None
        if original_task.due_date is not None:
            if original_task.recurring == "daily":
                new_due_date = original_task.due_date + timedelta(days=1)
            elif original_task.recurring == "weekly":
                new_due_date = original_task.due_date + timedelta(days=7)
            elif original_task.recurring == "monthly":
                # Approximate month by adding 30 days
                new_due_date = original_task.due_date + timedelta(days=30)

        # Create new task with same attributes as original, but with new values
        new_task = Task(
            id=self.next_id,
            title=original_task.title,
            description=original_task.description,
            completed=False,  # New recurring tasks start as incomplete
            priority=original_task.priority,
            tags=original_task.tags.copy(),  # Copy the tags list
            due_date=new_due_date,
            recurring=original_task.recurring,  # Carry over the recurring pattern
            created_at=datetime.now(),
            updated_at=datetime.now()
        )

        # Increment the next ID counter
        self.next_id += 1

        # Add the new task to the task list
        self.tasks.append(new_task)

        return new_task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was found and deleted, False if not found
        """
        task = self._get_task_by_id(task_id)
        if task is None:
            return False

        # Remove the task from the tasks list
        self.tasks.remove(task)
        return True

    def display_menu(self) -> None:
        """
        Display the main menu using Rich Panel.
        """
        menu_content = """
1. Add New Task
2. List All Tasks
3. Mark Task Complete/Incomplete
4. Delete Task
5. View Overdue Tasks
0. Quit
"""
        self.console.print(Panel(menu_content, title="Hackathon II Phase 1 - Todo Console App"))

    def handle_add_task(self) -> None:
        """
        Handle adding a new task via user input.
        """
        try:
            title = Prompt.ask("Enter task title [required]")
            description = Prompt.ask("Enter description [optional]", default="")

            priority = Prompt.ask("Enter priority [high/medium/low]", choices=["high", "medium", "low"], default="medium")

            tags_input = Prompt.ask("Enter tags (comma-separated) [optional]", default="")
            tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()] if tags_input else []

            due_date_input = Prompt.ask("Enter due date (e.g., 2026-01-10 or today/tomorrow) [optional]", default="")

            # Simple due date parsing
            due_date = None
            if due_date_input:
                try:
                    if due_date_input.lower() == "today":
                        due_date = datetime.combine(datetime.now().date(), datetime.max.time())  # End of today
                    elif due_date_input.lower() == "tomorrow":
                        due_date = datetime.combine((datetime.now().date() + timedelta(days=1)), datetime.max.time())  # End of tomorrow
                    else:
                        # Try to parse as YYYY-MM-DD
                        from datetime import datetime as dt
                        due_date = dt.strptime(due_date_input, "%Y-%m-%d").replace(hour=23, minute=59, second=59)
                except ValueError:
                    self.console.print(Panel(f"❌ Invalid date format: {due_date_input}. Use YYYY-MM-DD or 'today'/'tomorrow'.", style="red"))
                    return

            recurring = Prompt.ask("Is this recurring? [''/'daily'/'weekly'/'monthly']", choices=["", "daily", "weekly", "monthly"], default="")

            task = self.add_task(
                title=title,
                description=description,
                priority=priority,
                tags=tags,
                due_date=due_date,
                recurring=recurring
            )

            self.console.print(Panel(f"✓ Task added successfully! (ID: {task.id})", style="green"))
        except ValueError as e:
            self.console.print(Panel(f"❌ Error: {str(e)}", style="red"))
        except Exception as e:
            self.console.print(Panel(f"❌ Unexpected error: {str(e)}", style="red"))

    def handle_toggle_complete(self) -> None:
        """
        Handle toggling task completion status.
        """
        try:
            task_id = IntPrompt.ask("Enter task ID to toggle")

            task = self._get_task_by_id(task_id)
            if task is None:
                self.console.print(Panel(f"❌ Task with ID {task_id} not found.", style="red"))
                return

            self.toggle_complete(task_id)
            status = "completed" if task.completed else "incomplete"
            self.console.print(Panel(f"✓ Task marked as {status}!", style="green"))
        except ValueError:
            self.console.print(Panel("❌ Invalid task ID entered.", style="red"))
        except Exception as e:
            self.console.print(Panel(f"❌ Error: {str(e)}", style="red"))

    def handle_delete_task(self) -> None:
        """
        Handle deleting a task.
        """
        try:
            task_id = IntPrompt.ask("Enter task ID to delete")

            if self.delete_task(task_id):
                self.console.print(Panel("✓ Task deleted successfully!", style="green"))
            else:
                self.console.print(Panel(f"❌ Task with ID {task_id} not found.", style="red"))
        except ValueError:
            self.console.print(Panel("❌ Invalid task ID entered.", style="red"))
        except Exception as e:
            self.console.print(Panel(f"❌ Error: {str(e)}", style="red"))

    def handle_overdue(self) -> None:
        """
        Display only overdue tasks.
        """
        overdue_tasks = [task for task in self.tasks if task.is_overdue() and not task.completed]
        if not overdue_tasks:
            self.console.print(Panel("✓ No overdue tasks! Great job!", style="green"))
        else:
            self.console.print(Panel(f"⚠️  You have {len(overdue_tasks)} overdue task(s):", style="red"))
            self.display_tasks_table(overdue_tasks)

    def run(self) -> None:
        """
        Main application loop.
        """
        # Check for overdue tasks on startup
        overdue = [t for t in self.tasks if t.is_overdue() and not t.completed]
        if overdue:
            self.console.print(Panel(f"⚠️  You have {len(overdue)} overdue tasks! Use option 5 to view.", style="red"))

        while True:
            self.display_menu()

            try:
                choice = IntPrompt.ask("Enter your choice [0/1/2/3/4/5]")

                # Validate the choice is within the expected range
                if choice not in [0, 1, 2, 3, 4, 5]:
                    self.console.print(Panel("❌ Invalid choice. Please select 0-5.", style="red"))
                    continue

                if choice == 0:
                    self.console.print(Panel("Goodbye! 👋", style="green"))
                    break
                elif choice == 1:
                    self.handle_add_task()
                elif choice == 2:
                    self.list_tasks()
                elif choice == 3:
                    self.handle_toggle_complete()
                elif choice == 4:
                    self.handle_delete_task()
                elif choice == 5:
                    self.handle_overdue()
            except KeyboardInterrupt:
                self.console.print("\n[red]Goodbye![/red]")
                break
            except Exception as e:
                self.console.print(Panel(f"❌ Error: {str(e)}", style="red"))


def main():
    """
    Main entry point for the application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()