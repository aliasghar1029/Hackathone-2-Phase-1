# Implementation Tasks: In-Memory Python Console Todo App

**Task List ID:** 001-overall-project-tasks
**Version:** 1.0.0
**Date:** December 31, 2025
**Based on:** specs/001-todo-app/plan.md
**Status:** Ready for Implementation

These tasks are atomic, sequential, and in dependency order. Each task focuses on one file or one method.

---

## Dependencies & Parallel Execution

### User Story Completion Order
1. US1: Basic Task Management (Core CRUD operations)
2. US2: Search, Filter, Sort (Task discovery features)
3. US3: Advanced Features (Due dates, recurring tasks, overdue warnings)
4. US4: Console Interface (UI and user experience)

### Parallel Execution Examples
- T001-T003 [P] can run in parallel: Task dataclass and methods
- T017-T022 [P] can run in parallel: Various TodoApp helper methods
- T025-T027 [P] can run in parallel: Input validation and error handling methods

---

## Phase 1: Setup Tasks

- [ ] T001 Create project directory structure in src/
- [ ] T002 Create pyproject.toml with rich dependency
- [ ] T003 Create src/__init__.py empty file
- [ ] T004 Install rich library dependency

---

## Phase 2: Foundational Tasks

- [x] T005 [P] Create Task dataclass structure in src/task.py
- [x] T006 [P] Add Task validation methods in src/task.py
- [x] T007 [P] Add Task display methods in src/task.py
- [x] T008 Create TodoApp skeleton in src/main.py
- [x] T009 Add _get_task_by_id helper in TodoApp

---

## Phase 3: [US1] Basic Task Management

- [x] T010 [US1] Implement add_task method in src/main.py
- [ ] T011 [US1] Implement list_tasks method in src/main.py
- [ ] T012 [US1] Implement update_task method in src/main.py
- [x] T013 [US1] Implement delete_task method in src/main.py
- [ ] T014 [US1] Implement toggle_complete method in src/main.py
- [ ] T015 [US1] Test basic CRUD operations

### US1 Independent Test Criteria
- Add a task with all fields and verify it's stored
- List tasks and verify they display correctly
- Update a task and verify changes persist
- Delete a task and verify it's removed
- Toggle task completion and verify status changes

---

## Phase 4: [US2] Search, Filter, Sort

- [ ] T016 [US2] Implement search_tasks method in src/main.py
- [ ] T017 [P] [US2] Implement filter_by_status method in src/main.py
- [ ] T018 [P] [US2] Implement filter_by_priority method in src/main.py
- [ ] T019 [P] [US2] Implement filter_by_tag method in src/main.py
- [ ] T020 [US2] Implement filter_by_date_range method in src/main.py
- [ ] T021 [US2] Implement sort_tasks method in src/main.py
- [ ] T022 [US2] Integrate filters into list_tasks method in src/main.py

### US2 Independent Test Criteria
- Search tasks by keyword and verify correct matches
- Filter tasks by status and verify correct results
- Filter tasks by priority and verify correct results
- Sort tasks by different criteria and verify correct order
- Combine filters and verify correct results

---

## Phase 5: [US3] Advanced Features

- [ ] T023 [US3] Implement is_overdue method in src/task.py
- [ ] T024 [US3] Implement get_overdue_tasks method in src/main.py
- [x] T025 [US3] Implement create_recurring_instance method in src/main.py
- [ ] T026 [US3] Implement parse_due_date method in src/main.py
- [x] T027 [US3] Add recurring task logic to toggle_complete in src/main.py

### US3 Independent Test Criteria
- Mark task as overdue and verify it appears in overdue list
- Create recurring task and verify new instance created when completed
- Parse various date formats and verify correct datetime objects
- Add task with due date and verify proper handling

---

## Phase 6: [US4] Console Interface

- [x] T028 [US4] Implement display_tasks_table method in src/main.py
- [x] T029 [US4] Implement display_menu method in src/main.py
- [ ] T030 [US4] Implement get_task_input method in src/main.py
- [ ] T031 [US4] Implement get_update_input method in src/main.py
- [ ] T032 [US4] Implement get_filter_choice method in src/main.py
- [ ] T033 [US4] Implement get_sort_choice method in src/main.py
- [ ] T034 [US4] Implement display_error method in src/main.py
- [ ] T035 [US4] Implement display_success method in src/main.py
- [ ] T036 [US4] Implement display_warning method in src/main.py
- [x] T037 [US4] Implement command handlers for all menu options in src/main.py
- [x] T038 [US4] Implement main run() loop in src/main.py
- [x] T039 [US4] Add main() entry point in src/main.py

### US4 Independent Test Criteria
- Menu displays correctly with all options
- Tasks display in formatted Rich table
- User input is properly validated and handled
- Error messages display in Rich panels
- Application runs and exits cleanly

---

## Phase 7: Polish & Cross-Cutting Concerns

- [ ] T040 Add comprehensive docstrings to all classes and methods
- [ ] T041 Add type hints to all functions and methods
- [ ] T042 Create README.md with project description and usage
- [ ] T043 Test all user stories together for integration
- [ ] T044 Perform final code review and cleanup
- [ ] T045 Document any remaining implementation details

---

## Implementation Strategy

### MVP Scope (US1 only)
- Tasks T001-T015 implement basic task management
- Minimum viable product includes: add, list, update, delete, toggle tasks
- Console interface not required for MVP but makes it user-friendly

### Incremental Delivery
- **MVP**: Basic CRUD operations (US1)
- **Phase 2**: Search, filter, sort (US2)
- **Phase 3**: Advanced features (US3)
- **Phase 4**: Full console experience (US4)

---

**Task List Status:** ✅ Ready for Implementation
**Next Step:** Begin with Phase 1 setup tasks