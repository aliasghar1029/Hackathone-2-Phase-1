# Project Specification: In-Memory Python Console Todo App

**Spec ID:** 001-overall-project
**Version:** 1.0.0
**Date:** December 31, 2025
**Status:** Draft → Ready for Generation
**Author:** Spec-Kit Plus Workflow

---

## 1. Project Overview

### 1.1 Project Identity
- **Name:** Hackathon II Phase 1 - In-Memory Python Console Todo App
- **Type:** Console Application
- **Language:** Python 3.13+
- **Primary Library:** Rich (for console UI)
- **Storage:** In-memory (no persistence)

### 1.2 Purpose
Build a feature-rich, interactive console-based todo application with beautiful UI, comprehensive task management capabilities, and an extensible architecture designed for future agent integration and reusable intelligence.

### 1.3 Success Criteria
- All basic, intermediate, and advanced features functional
- Beautiful Rich-based console interface
- Clean, type-hinted, maintainable code
- Zero runtime errors for valid user inputs
- Graceful error handling for invalid inputs
-───────────────────────────────────────┐
│      In-Memory Storage                  │
│  - List[Task]                           │
│  - Auto-incrementing ID counter         │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│         Task Dataclass (task.py)        │
│  - Data Model                           │
│  - Validation Methods                   │
│  - Helper Methods                       │
└─────────────────────────────────────────┘
```

### 2.2 Component Responsibilities

#### Task Dataclass (`src/task.py`)
- Define task data structure
- Provide validation logic
- Implement comparison methods for sorting
- Helper methods for display formatting

#### TodoApp Class (`src/main.py`)
- Manage task collection (list of Task objects)
- Implement all CRUD operations
- Handle search, filter, and sort operations
- Manage recurring task logic
- Detect and flag overdue tasks
- Provide clean interface for future agent integration

#### Console Interface (`src/main.py`)
- Display interactive menu using Rich
- Handle user input and validation
- Render tasks in beautiful Rich tables
- Show confirmations and error messages
- Manage application flow and loop

---

## 3. Data Model Specification

### 3.1 Task Dataclass

**File:** `src/task.py`

```python
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    """
    Task data model for todo application.

    Attributes:
        id: Unique task identifier (auto-incremented)
        title: Task title (required)
        description: Detailed task description
        completed: Completion status
        priority: Task priority level
        tags: List of category tags
        due_date: Optional deadline
        recurring: Recurrence pattern (empty string if not recurring)
        created_at: Task creation timestamp
        updated_at: Last modification timestamp
    """
    id: int
    title: str
    description: str
    completed: bool = False
    priority: str = "medium"  # Options: "high", "medium", "low"
    tags: list[str] = field(default_factory=list)
    due_date: Optional[datetime] = None
    recurring: str = ""  # Options: "daily", "weekly", "monthly", or ""
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
```

### 3.2 Field Specifications

| Field | Type | Required | Default | Validation Rules |
|-------|------|----------|---------|------------------|
| `id` | `int` | Yes | Auto-increment | Positive integer, unique |
| `title` | `str` | Yes | N/A | Non-empty string, max 200 chars |
| `description` | `str` | Yes | Empty string | Max 1000 chars |
| `completed` | `bool` | No | `False` | Boolean only |
| `priority` | `str` | No | `"medium"` | Must be: "high", "medium", or "low" |
| `tags` | `list[str]` | No | `[]` | List of strings, each tag max 50 chars |
| `due_date` | `Optional[datetime]` | No | `None` | Valid datetime or None |
| `recurring` | `str` | No | `""` | Must be: "", "daily", "weekly", "monthly" |
| `created_at` | `datetime` | No | `datetime.now()` | Auto-generated on creation |
| `updated_at` | `datetime` | No | `datetime.now()` | Auto-updated on modification |

### 3.3 Task Methods

**Required Methods:**
- `__post_init__()`: Validate fields after initialization
- `is_overdue() -> bool`: Check if task is overdue
- `days_until_due() -> Optional[int]`: Calculate days until due date
- `priority_value() -> int`: Return numeric priority for sorting (high=3, medium=2, low=1)
- `update_timestamp()`: Update `updated_at` to current time
- `matches_keyword(keyword: str) -> bool`: Check if keyword appears in title or description
- `has_tag(tag: str) -> bool`: Check if task has specific tag

---

## 4. TodoApp Class Specification

### 4.1 Class Structure

**File:** `src/main.py`

```python
class TodoApp:
    """
    Main application class for todo management.

    Manages task collection and provides all CRUD operations,
    search, filter, sort, and recurring task functionality.
    """

    def __init__(self):
        self.tasks: list[Task] = []
        self.next_id: int = 1
```

### 4.2 Core Operations (Basic Features)

#### 4.2.1 Add Task
```python
def add_task(
    self,
    title: str,
    description: str = "",
    priority: str = "medium",
    tags: list[str] = None,
    due_date: Optional[datetime] = None,
    recurring: str = ""
) -> Task:
    """
    Create and add a new task.

    Args:
        title: Task title (required)
        description: Task description
        priority: Priority level (high/medium/low)
        tags: List of tags
        due_date: Optional due date
        recurring: Recurrence pattern

    Returns:
        Created Task object

    Raises:
        ValueError: If validation fails
    """
```

**Requirements:**
- Auto-assign ID using `self.next_id`, then increment
- Validate all inputs before creating Task
- Add task to `self.tasks` list
- Return created Task object
- Handle invalid priority values gracefully

#### 4.2.2 List Tasks
```python
def list_tasks(
    self,
    filter_completed: Optional[bool] = None,
    filter_priority: Optional[str] = None,
    filter_tag: Optional[str] = None,
    sort_by: str = "id",
    reverse: bool = False
) -> list[Task]:
    """
    List all tasks with optional filtering and sorting.

    Args:
        filter_completed: Filter by completion status
        filter_priority: Filter by priority level
        filter_tag: Filter by tag
        sort_by: Sort field (id/title/priority/due_date)
        reverse: Reverse sort order

    Returns:
        Filtered and sorted list of tasks
    """
```

**Requirements:**
- Return copy of tasks list (don't expose internal list)
- Apply filters if specified
- Apply sorting based on `sort_by` parameter
- Support sort fields: "id", "title", "priority", "due_date", "created_at"
- Handle None due_dates in sorting (place at end)

#### 4.2.3 Update Task
```python
def update_task(
    self,
    task_id: int,
    title: Optional[str] = None,
    description: Optional[str] = None,
    priority: Optional[str] = None,
    tags: Optional[list[str]] = None,
    due_date: Optional[datetime] = None,
    recurring: Optional[str] = None
) -> Task:
    """
    Update existing task fields.

    Args:
        task_id: ID of task to update
        title: New title (if provided)
        description: New description (if provided)
        priority: New priority (if provided)
        tags: New tags list (if provided)
        due_date: New due date (if provided)
        recurring: New recurring pattern (if provided)

    Returns:
        Updated Task object

    Raises:
        ValueError: If task_id not found or validation fails
    """
```

**Requirements:**
- Find task by ID
- Update only provided fields (None means no change)
- Validate new values before updating
- Update `updated_at` timestamp
- Return updated Task object
- Raise ValueError if task not found

#### 4.2.4 Delete Task
```python
def delete_task(self, task_id: int) -> bool:
    """
    Delete task by ID.

    Args:
        task_id: ID of task to delete

    Returns:
        True if deleted, False if not found
    """
```

**Requirements:**
- Find and remove task from list
- Return True if successful, False if task not found
- No error raising (return False instead)

#### 4.2.5 Mark Complete/Incomplete
```python
def toggle_complete(self, task_id: int) -> Task:
    """
    Toggle task completion status.

    Args:
        task_id: ID of task to toggle

    Returns:
        Updated Task object

    Raises:
        ValueError: If task_id not found
    """
```

**Requirements:**
- Find task by ID
- Toggle `completed` field
- If task is recurring and being marked complete, create next instance
- Update `updated_at` timestamp
- Return updated Task object
- Raise ValueError if task not found

### 4.3 Intermediate Features

#### 4.3.1 Search Tasks
```python
def search_tasks(self, keyword: str) -> list[Task]:
    """
    Search tasks by keyword in title or description.

    Args:
        keyword: Search keyword (case-insensitive)

    Returns:
        List of matching tasks
    """
```

**Requirements:**
- Case-insensitive search
- Search in both title and description fields
- Return all matching tasks
- Return empty list if no matches

#### 4.3.2 Filter by Status
```python
def filter_by_status(self, completed: bool) -> list[Task]:
    """
    Filter tasks by completion status.

    Args:
        completed: True for completed, False for incomplete

    Returns:
        List of tasks matching status
    """
```

#### 4.3.3 Filter by Priority
```python
def filter_by_priority(self, priority: str) -> list[Task]:
    """
    Filter tasks by priority level.

    Args:
        priority: Priority level (high/medium/low)

    Returns:
        List of tasks matching priority

    Raises:
        ValueError: If invalid priority
    """
```

#### 4.3.4 Filter by Date Range
```python
def filter_by_date_range(
    self,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None
) -> list[Task]:
    """
    Filter tasks by due date range.

    Args:
        start_date: Start of range (inclusive)
        end_date: End of range (inclusive)

    Returns:
        List of tasks with due dates in range
    """
```

**Requirements:**
- Include tasks with due_date between start and end (inclusive)
- If start_date is None, no lower bound
- If end_date is None, no upper bound
- Exclude tasks with no due_date

#### 4.3.5 Sort Tasks
```python
def sort_tasks(
    self,
    tasks: list[Task],
    sort_by: str,
    reverse: bool = False
) -> list[Task]:
    """
    Sort tasks by specified field.

    Args:
        tasks: List of tasks to sort
        sort_by: Field to sort by (id/title/priority/due_date/created_at)
        reverse: Reverse sort order

    Returns:
        Sorted list of tasks
    """
```

**Requirements:**
- Support sorting by: id, title, priority, due_date, created_at
- Handle None values in due_date (place at end)
- Use priority_value() method for priority sorting
- Return new sorted list (don't modify input)

### 4.4 Advanced Features

#### 4.4.1 Get Overdue Tasks
```python
def get_overdue_tasks(self) -> list[Task]:
    """
    Get all incomplete tasks that are overdue.

    Returns:
        List of overdue tasks
    """
```

**Requirements:**
- Only return incomplete tasks
- Only return tasks with due_date in the past
- Sort by due_date (oldest first)

#### 4.4.2 Create Recurring Instance
```python
def create_recurring_instance(self, task: Task) -> Task:
    """
    Create next instance of recurring task.

    Args:
        task: Original recurring task

    Returns:
        New task instance with updated due date

    Logic:
        - daily: add 1 day to due_date
        - weekly: add 7 days to due_date
        - monthly: add 1 month to due_date
    """
```

**Requirements:**
- Create new task with same attributes as original
- Reset `completed` to False
- Update `due_date` based on recurring pattern:
  - "daily": add 1 day
  - "weekly": add 7 days
  - "monthly": add 1 month (use relativedelta or manual calculation)
- New task gets new ID
- New task has new `created_at` timestamp
- Original task remains unchanged

#### 4.4.3 Parse Due Date
```python
def parse_due_date(self, date_str: str) -> datetime:
    """
    Parse user-friendly date string to datetime.

    Args:
        date_str: Date string (e.g., "2025-01-15", "tomorrow", "next week")

    Returns:
        Parsed datetime object

    Raises:
        ValueError: If date string cannot be parsed

    Supported formats:
        - ISO format: "2025-01-15" or "2025-01-15 14:30"
        - Relative: "today", "tomorrow"
        - Future: "in 3 days", "in 1 week"
    """
```

**Requirements:**
- Support ISO date format (YYYY-MM-DD)
- Support ISO datetime format (YYYY-MM-DD HH:MM)
- Support "today" (current date at 23:59)
- Support "tomorrow" (next day at 23:59)
- Support "in X days" (X days from now at 23:59)
- Support "in X weeks" (X*7 days from now at 23:59)
- Raise ValueError with helpful message if parsing fails

---

## 5. Console Interface Specification

### 5.1 Main Menu

**Display using Rich Panel:**
```
╭──────────────────── Todo App Menu ────────────────────╮
│                                                        │
│  1. Add Task                                          │
│  2. List All Tasks                                    │
│  3. Update Task                                       │
│  4. Delete Task                                       │
│  5. Mark Complete/Incomplete                          │
│  6. Search Tasks                                      │
│  7. Filter Tasks                                      │
│  8. Sort Tasks                                        │
│  9. View Overdue Tasks                                │
│  0. Exit                                              │
│                                                        │
╰────────────────────────────────────────────────────────╯
```

### 5.2 Task Display Table

**Use Rich Table with columns:**

| ID | Title | Status | Priority | Tags | Due Date | Overdue? |
|----|-------|--------|----------|------|----------|----------|
| 1 | Buy groceries | ○ | medium | personal | 2025-12-31 | ⚠️ Yes |
| 2 | Finish report | ✓ | high | work | 2026-01-05 | No |

**Table Specifications:**
- **Column: ID** - Integer, right-aligned
- **Column: Title** - String, left-aligned, truncate if > 40 chars
- **Column: Status** - "✓" for complete, "○" for incomplete
- **Column: Priority** - Color-coded:
  - High: Red
  - Medium: Yellow
  - Low: Green
- **Column: Tags** - Comma-separated, italic style
- **Column: Due Date** - Format: YYYY-MM-DD, or "No due date"
- **Column: Overdue?** - "⚠️ Yes" in red if overdue, "No" otherwise

### 5.3 User Input Flows

#### 5.3.1 Add Task Flow
```
Enter task title: [user input]
Enter description (optional): [user input]
Enter priority (high/medium/low) [medium]: [user input]
Enter tags (comma-separated, optional): [user input]
Enter due date (YYYY-MM-DD or 'tomorrow' or 'in X days', optional): [user input]
Is this recurring? (daily/weekly/monthly/no) [no]: [user input]

✓ Task added successfully! (ID: 5)
```

#### 5.3.2 Update Task Flow
```
Enter task ID to update: [user input]
[Display current task details]

Leave blank to keep current value:
New title [Current Title]: [user input]
New description [Current Description]: [user input]
New priority [medium]: [user input]
New tags [work, urgent]: [user input]
New due date [2025-12-31]: [user input]
New recurring pattern [weekly]: [user input]

✓ Task updated successfully!
```

#### 5.3.3 Delete Task Flow
```
Enter task ID to delete: [user input]
[Display task details]

Are you sure you want to delete this task? (yes/no): [user input]

✓ Task deleted successfully!
```

#### 5.3.4 Search Flow
```
Enter search keyword: [user input]

Found 3 matching tasks:
[Display results table]
```

#### 5.3.5 Filter Flow
```
Filter by:
1. Status (complete/incomplete)
2. Priority (high/medium/low)
3. Date range
4. Tag

Enter choice: [user input]
[Prompt for specific filter value]

[Display filtered results table]
```

### 5.4 Error Handling & Validation

**Error Display (using Rich Panel with red border):**
```
╭─────────────────── Error ───────────────────╮
│  ❌ Task ID not found.                      │
│  Please enter a valid task ID.              │
╰─────────────────────────────────────────────╯
```

**Common Validation Rules:**
- Task ID: Must be positive integer, must exist
- Title: Cannot be empty
- Priority: Must be "high", "medium", or "low"
- Due date: Must be valid date format
- Recurring: Must be "", "daily", "weekly", or "monthly"
- Yes/No prompts: Accept "yes", "y", "no", "n" (case-insensitive)

### 5.5 Overdue Warning on Startup

**Display if overdue tasks exist:**
```
╭─────────────────── Warning ──────────────────╮
│  ⚠️  You have 3 overdue tasks!               │
│  Use option 9 to view them.                  │
╰──────────────────────────────────────────────╯
```

---

## 6. Project Structure

### 6.1 Directory Layout
```
hackathon-todo-app/
├── .specify/
│   ├── memory/
│   │   ├── constitution.md
│   │   └── CLAUDE.md
│   └── specs/
│       ├── 001-overall-project/
│       │   └── spec.md                    # This file
│       ├── 002-task-dataclass/
│       │   └── spec.md                    # Future: Task implementation spec
│       ├── 003-todoapp-class/
│       │   └── spec.md                    # Future: TodoApp implementation spec
│       ├── 004-console-interface/
│       │   └── spec.md                    # Future: UI implementation spec
│       └── 005-recurring-logic/
│           └── spec.md                    # Future: Recurring tasks spec
├── src/
│   ├── __init__.py
│   ├── task.py                           # Task dataclass
│   └── main.py                           # TodoApp class + console interface
├── .python-version                        # 3.13
├── pyproject.toml
├── uv.lock
└── README.md
```

### 6.2 Dependencies

**pyproject.toml:**
```toml
[project]
name = "hackathon-todo-app"
version = "1.0.0"
requires-python = ">=3.13"
dependencies = [
    "rich>=13.7.0",
]
```

---

## 7. Implementation Requirements

### 7.1 Code Quality Standards

**Type Hints:**
- All function signatures must have complete type hints
- All class attributes must have type annotations
- Use `Optional[T]` for nullable types
- Use `list[T]` for generic lists (not `List[T]`)

**Docstrings:**
- All public functions and methods must have docstrings
- Use Google-style docstring format
- Include Args, Returns, and Raises sections

**Error Handling:**
- Validate all user inputs before processing
- Use `ValueError` for validation errors
- Display user-friendly error messages in console
- Never crash on invalid input

**Code Organization:**
- Maximum 50 lines per function
- Clear separation of concerns
- No global variables except single `TodoApp` instance
- DRY principle: no code duplication

### 7.2 Rich Library Usage

**Required Rich Components:**
- `Console`: For all output
- `Table`: For task listings
- `Panel`: For menus and error messages
- `Prompt`: For user input (with validation)
- `Confirm`: For yes/no confirmations

**Color Scheme:**
- High priority: `red`
- Medium priority: `yellow`
- Low priority: `green`
- Completed tasks: `dim` style
- Overdue warnings: `red bold`
- Success messages: `green`
- Error messages: `red`

### 7.3 Future Agent Integration Considerations

**Design Principles:**
- Clean, well-documented public API on TodoApp class
- Each method does one thing well
- Methods return data rather than printing to console (separation of concerns)
- Easy to extend Task class with new fields
- Clear interfaces for search/filter/sort operations

**Extension Points:**
- Task class can add: subtasks, dependencies, time estimates
- TodoApp can add: persistence layer, undo/redo, task templates
- Console interface can be replaced with API or GUI

---

## 8. Testing Scenarios

### 8.1 Basic Operations Test
1. Start app → should show empty task list
2. Add 3 tasks with different priorities
3. List tasks → should show all 3
4. Mark one complete → status should update
5. Delete one task → should have 2 tasks
6. Update task title → should reflect changes

### 8.2 Filtering Test
1. Add tasks with various priorities and tags
2. Filter by high priority → should show only high priority
3. Filter by specific tag → should show only tagged tasks
4. Filter by completed status → should show only completed

### 8.3 Sorting Test
1. Add tasks with different due dates
2. Sort by due date → should be in chronological order
3. Sort by priority → should be high, medium, low
4. Sort by title → should be alphabetical

### 8.4 Advanced Features Test
1. Add task with due date in past → should show as overdue
2. Add recurring weekly task
3. Mark recurring task complete → should create next week's instance
4. Restart app → should show overdue warning if applicable

### 8.5 Edge Cases
1. Try to delete non-existent task ID → should show error
2. Try to update with invalid priority → should show error
3. Enter invalid date format → should show error and re-prompt
4. Search with no matches → should show "no tasks found" message
5. Sort tasks when list is empty → should handle gracefully

---

## 9. Deliverables Checklist

### 9.1 Code Files
- [ ] `src/task.py` - Complete Task dataclass with all methods
- [ ] `src/main.py` - Complete TodoApp class and console interface
- [ ] `src/__init__.py` - Empty file for package structure

### 9.2 Documentation
- [ ] `README.md` - Usage instructions and feature overview
- [ ] All code has complete type hints
- [ ] All public methods have docstrings

### 9.3 Specifications
- [ ] This spec document in `.specify/specs/001-overall-project/spec.md`
- [ ] Constitution in `.specify/memory/constitution.md`
- [ ] CLAUDE.md in `.specify/memory/CLAUDE.md`

### 9.4 Project Setup
- [ ] `pyproject.toml` configured correctly
- [ ] `.python-version` file with 3.13
- [ ] Dependencies installed via `uv add rich`

---

## 10. Acceptance Criteria

### 10.1 Functional Requirements
✅ All basic features (add, list, update, delete, toggle) work correctly
✅ All intermediate features (priority, tags, search, filter, sort) work correctly
✅ All advanced features (due dates, overdue detection, recurring tasks) work correctly
✅ Beautiful Rich-based UI with colored tables
✅ Graceful error handling for all invalid inputs
✅ Console menu loop is intuitive and user-friendly

### 10.2 Code Quality Requirements
✅ All functions have complete type hints
✅ All public methods have docstrings
✅ No runtime errors during normal operation
✅ Code follows PEP 8 style guidelines
✅ Maximum 50 lines per function
✅ No code duplication

### 10.3 Architecture Requirements
✅ Clean separation: Task model, TodoApp logic, Console interface
✅ In-memory storage using list of Task objects
✅ Auto-incrementing integer IDs
✅ Extensible design for future enhancements
✅ Methods designed for potential agent integration

---

## 11. Future Enhancements (Out of Scope for Phase 1)

### 11.1 Phase 2 Possibilities
- File persistence (JSON or SQLite)
- Undo/redo functionality
- Task templates
- Subtasks and dependencies
- Time tracking
- Task notes and comments

### 11.2 Agent Integration Ideas
- Natural language task creation
- AI-powered task prioritization
- Smart due date suggestions
- Automatic task categorization
- Task breakdown recommendations

### 11.3 UI Enhancements
- Progress bars for task completion percentage
- Calendar view
- Gantt chart for tasks with dependencies
- Dashboard with statistics

---

## 12. Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | 2025-12-31 | Spec-Kit Plus | Initial comprehensive specification |

---

## 13. Next Steps

1. **Review this specification** for completeness and accuracy
2. **Create detailed sub-specs** in respective folders:
   - `002-task-dataclass/spec.md`
   - `003-todoapp-class/spec.md`
   - `004-console-interface/spec.md`
3. **Generate code** from approved specs using Claude
4. **Validate** generated code against this specification
5. **Test** all features systematically
6. **Document** any deviations or learnings

---

**Specification Status:** ✅ Ready for Review → Ready for Code Generation
**Estimated Implementation Time:** 2-4 hours (via spec-driven generation)
**Complexity Level:** Medium (well-defined requirements, clear architecture)

---