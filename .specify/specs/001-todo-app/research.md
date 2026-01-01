# Research Findings: Todo App Implementation

**Date:** December 31, 2025
**Feature:** In-Memory Python Console Todo App
**Based on:** specs/001-todo-app/spec.md

---

## 1. Unknowns Resolved

### 1.1 Date Parsing Library Decision

**Decision:** Use Python's built-in `datetime` and `dateutil` libraries for parsing relative dates

**Rationale:**
- Python's `datetime.strptime()` can handle standard formats like "YYYY-MM-DD"
- For relative dates like "tomorrow", "in 3 days", we can implement custom parsing logic
- `dateutil.parser` can be used for more complex parsing if needed
- No external dependencies beyond standard library for basic functionality

**Implementation approach:**
- Parse ISO formats with `datetime.fromisoformat()`
- Implement custom logic for "today", "tomorrow", "in X days/weeks"
- Use `timedelta` for date arithmetic

**Alternatives considered:**
- `dateutil.parse`: More complex but handles many formats automatically
- Third-party libraries like `moment` (not Python): Would add dependencies

---

### 1.2 Monthly Recurrence Calculation

**Decision:** Use `dateutil.relativedelta` for accurate monthly recurrence calculation

**Rationale:**
- Standard `timedelta` doesn't handle months properly (not all months have same days)
- `relativedelta` handles month-end dates correctly (Jan 31 + 1 month = Feb 28/29)
- This ensures recurring tasks maintain their intended recurrence pattern

**Implementation approach:**
- Use `from dateutil.relativedelta import relativedelta`
- For monthly recurrence: `current_date + relativedelta(months=1)`
- For daily: `current_date + timedelta(days=1)`
- For weekly: `current_date + timedelta(days=7)`

**Alternatives considered:**
- Simple `timedelta(days=30)`: Would cause drift over time
- Manual calculation: Error-prone and complex

---

### 1.3 Task ID Type Decision

**Decision:** Use integer IDs as specified in the functional requirements

**Rationale:**
- The feature specification in section 5 clearly states: "id (int)" for the Task Entity
- The specification takes precedence over the example code in the constitution
- Integer IDs are more efficient and appropriate for auto-incrementing sequences
- Integer IDs align with the requirement for "auto-incrementing integer IDs" (REQ-002)

**Implementation approach:**
- Use `int` type for Task.id field
- Implement auto-incrementing with a next_id counter in TodoApp
- Start with ID 1 and increment for each new task

**Alternatives considered:**
- String IDs: More complex, no clear benefit for this use case
- UUID: Overkill for in-memory application, harder to remember for users

---

## 2. Additional Research Findings

### 2.1 Rich Library Best Practices

**Decision:** Use Rich components consistently for all UI elements

**Rationale:**
- Aligns with the constitution requirement to use Rich library
- Provides consistent, attractive UI
- Built-in support for colors, tables, panels, and prompts

**Key components to use:**
- `Console` for output
- `Table` for task listings
- `Panel` for menus and messages
- `Prompt` for user input
- `Confirm` for yes/no questions

---

### 2.2 Error Handling Strategy

**Decision:** Implement comprehensive error handling with user-friendly messages

**Rationale:**
- Aligns with constitution requirement for graceful error handling
- Provides good user experience
- Prevents application crashes

**Implementation approach:**
- Use custom exceptions for domain-specific errors
- Validate inputs before processing
- Display helpful error messages using Rich panels
- Never crash on invalid user input

---

## 3. Technology Stack Confirmation

### 3.1 Python Version
- **Confirmed:** Python 3.13+ as required by constitution
- **Rationale:** Latest Python features and security updates

### 3.2 Dependencies
- **Required:** `rich` library for UI components
- **Optional:** `dateutil` for advanced date operations (if needed)

---

**Research Status:** ✅ Complete
**Next Step:** Proceed with implementation based on these findings