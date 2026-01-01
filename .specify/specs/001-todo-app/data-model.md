# Data Model: Todo App Task Structure

**Date:** December 31, 2025
**Feature:** In-Memory Python Console Todo App
**Based on:** specs/001-todo-app/spec.md

---

## 1. Core Entity: Task

### 1.1 Attributes

| Field | Type | Required | Default | Validation |
|-------|------|----------|---------|------------|
| `id` | `int` | Yes | Auto-incremented | Positive integer, unique |
| `title` | `str` | Yes | N/A | Non-empty, max 200 chars |
| `description` | `str` | No | Empty string | Max 1000 chars |
| `completed` | `bool` | No | `False` | Boolean only |
| `priority` | `str` | No | `"medium"` | Must be: "high", "medium", "low" |
| `tags` | `list[str]` | No | `[]` | List of strings, each tag max 50 chars |
| `due_date` | `Optional[datetime]` | No | `None` | Valid datetime or None |
| `recurring` | `str` | No | `""` | Must be: "", "daily", "weekly", "monthly" |
| `created_at` | `datetime` | No | `datetime.now()` | Auto-generated on creation |
| `updated_at` | `datetime` | No | `datetime.now()` | Auto-updated on modification |

### 1.2 Validation Rules

1. **Title Validation**:
   - Cannot be empty or whitespace-only
   - Maximum 200 characters
   - Must contain at least one non-whitespace character

2. **Description Validation**:
   - Maximum 1000 characters
   - Can be empty

3. **Priority Validation**:
   - Must be one of: "high", "medium", "low"
   - Case-insensitive validation
   - Default to "medium" if not specified

4. **Tags Validation**:
   - Each tag maximum 50 characters
   - No empty tags allowed
   - Duplicate tags removed

5. **Due Date Validation**:
   - Must be valid datetime object or None
   - No validation for future/past restrictions

6. **Recurring Validation**:
   - Must be one of: "", "daily", "weekly", "monthly"
   - Case-insensitive validation
   - Default to empty string if not specified

### 1.3 State Transitions

1. **Task Creation**:
   - `id` assigned via auto-increment
   - `completed` set to `False`
   - `created_at` and `updated_at` set to current time
   - All other fields set from input parameters

2. **Task Update**:
   - `updated_at` updated to current time
   - Only specified fields are modified
   - Other fields remain unchanged

3. **Task Completion Toggle**:
   - `completed` field flips between True/False
   - `updated_at` updated to current time

4. **Recurring Task Completion**:
   - When marked complete, new instance created with same attributes
   - New instance has `completed = False` and new due date
   - Original task status changes but attributes preserved

---

## 2. Entity Relationships

### 2.1 Task to TodoApp Relationship
- **Type**: One-to-Many (TodoApp contains many Tasks)
- **Cardinality**: One TodoApp → Many Tasks
- **Implementation**: `self.tasks: list[Task]` in TodoApp class

### 2.2 Task Self-Relationship (Recurring)
- **Type**: Self-referencing relationship for recurring tasks
- **Cardinality**: One Task → Zero or One next instance
- **Implementation**: When a recurring task is completed, a new Task is created based on the original

---

## 3. Entity Behaviors

### 3.1 Task Methods

#### 3.1.1 Validation Methods
- `is_overdue() -> bool`: Returns True if task is incomplete and due date is in the past
- `days_until_due() -> Optional[int]`: Returns days until due (positive) or days overdue (negative)
- `validate_priority(priority: str) -> bool`: Validates priority value
- `validate_recurring(recurring: str) -> bool`: Validates recurring pattern

#### 3.1.2 Comparison Methods
- `priority_value() -> int`: Returns numeric value for priority (high=3, medium=2, low=1)
- `__lt__(other) -> bool`: Enables sorting by priority value and other criteria

#### 3.1.3 Search Methods
- `matches_keyword(keyword: str) -> bool`: Case-insensitive search in title and description
- `has_tag(tag: str) -> bool`: Case-insensitive tag matching

#### 3.1.4 Utility Methods
- `update_timestamp()`: Updates `updated_at` to current time
- `status_symbol() -> str`: Returns "✓" if complete, "○" if incomplete
- `priority_color() -> str`: Returns Rich color string for priority
- `format_due_date() -> str`: Returns formatted due date string or "No due date"
- `format_tags() -> str`: Returns comma-separated tag string

---

## 4. Data Constraints

### 4.1 Primary Keys
- `id` serves as the primary key for each Task
- Auto-incremented integer value
- Unique across all tasks in the application session

### 4.2 Data Integrity
- All timestamps are stored in local time zone
- Task IDs are never reused during a session
- Completed tasks maintain all other attributes unchanged
- Due dates can be in the past, present, or future

### 4.3 Business Rules
1. **Uniqueness**: Task IDs must be unique within the application
2. **Immutability**: `id` and `created_at` cannot be changed after creation
3. **Timestamps**: `updated_at` must be updated whenever any field changes
4. **Recurrence**: When a recurring task is completed, a new instance is created automatically
5. **Validation**: All validation rules must pass before a task is created or updated

---

## 5. Data Lifecycle

### 5.1 Creation
1. Input validation occurs
2. Auto-incremented ID assigned
3. Timestamps set
4. Task added to TodoApp collection

### 5.2 Update
1. Find existing task by ID
2. Validate changes
3. Apply changes to specified fields
4. Update `updated_at` timestamp

### 5.3 Deletion
1. Find task by ID
2. Remove from TodoApp collection
3. Task object becomes unreferenced

### 5.4 Completion
1. Find task by ID
2. Toggle `completed` field
3. Update `updated_at` timestamp
4. If recurring, create new instance with same attributes

---

## 6. API Contracts

### 6.1 Task Creation Contract
```
Input: title (str), description (str), priority (str), tags (list[str]),
       due_date (datetime), recurring (str)
Output: Task object
Validation: All input validation rules applied
```

### 6.2 Task Update Contract
```
Input: task_id (int), field updates (optional parameters)
Output: Updated Task object
Validation: Only valid changes applied, timestamps updated
```

### 6.3 Task Query Contracts
```
Search: keyword (str) → list[Task]
Filter: filter parameters → list[Task]
Sort: sort_by (str), reverse (bool) → list[Task]
```

---

**Data Model Status:** ✅ Complete
**Next Step:** Implement Task dataclass based on this model