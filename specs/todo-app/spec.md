# Feature Specification: Todo Console Application (Phase I)

**Feature Branch**: `001-todo-app-core`
**Created**: 2024-12-31
**Status**: Draft
**Input**: User description: "Core Features: Basic CRUD (Add, List, Delete, Mark Done), filtering by status, and support for due dates. CLI: Subcommand-based interface (e.g., `todo add`, `todo list`). Architecture: In-memory storage for Phase I, following the Library-First principles in the constitution."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Basic Task Management (Add/List) (Priority: P1)

As a user, I want to add new todo items with a title and description, and see them in a list, so I can keep track of my work.

**Why this priority**: Fundamental value proposition of the application. Without adding and listing, the app is non-functional.

**Independent Test**: Can be fully tested by running `todo add` followed by `todo list` and verifying the output shows the added task.

**Acceptance Scenarios**:

1. **Given** an empty todo list, **When** I run `todo add "Buy Milk" --desc "Go to grocery store"`, **Then** the system should confirm the task was added.
2. **Given** one task exists, **When** I run `todo list`, **Then** the output should show "Buy Milk" with its description and status (incomplete).

---

### User Story 2 - Task Completion (Priority: P1)

As a user, I want to mark tasks as done so that I can see what I have accomplished.

**Why this priority**: Essential for productivity tracking.

**Independent Test**: Can be tested by marking a task ID as done and verifying its status in the list output.

**Acceptance Scenarios**:

1. **Given** task #1 is "incomplete", **When** I run `todo done 1`, **Then** the system should confirm task #1 is marked as completed.
2. **Given** task #1 is "complete", **When** I run `todo list`, **Then** the output should show task #1 with a "Done" or "Completed" status.

---

### User Story 3 - Task Deletion (Priority: P2)

As a user, I want to delete tasks that are no longer relevant.

**Why this priority**: Necessary for maintaining a clean and relevant list over time.

**Independent Test**: Can be tested by deleting a task ID and verifying it no longer appears in the list.

**Acceptance Scenarios**:

1. **Given** task #1 exists, **When** I run `todo delete 1`, **Then** the system should confirm deletion and subsequent `todo list` should not show task #1.

---

### User Story 4 - Filtering and Due Dates (Priority: P2)

As a user, I want to assign due dates to tasks and filter the list by status (Done/Todo) to manage my time and focus.

**Why this priority**: Adds organizational depth beyond simple CRUD.

**Independent Test**: Can be tested by adding tasks with dates and using filter flags in the list command.

**Acceptance Scenarios**:

1. **Given** multiple tasks with different statuses, **When** I run `todo list --status todo`, **Then** only incomplete tasks should be displayed.
2. **Given** a task added with `todo add "Pay Bill" --due 2025-01-05`, **When** I run `todo list`, **Then** the due date should be visible next to the task.

---

### User Story 5 - Task Modification (Priority: P2)

As a user, I want to update an existing task's title, description, or due date so that I can correct errors or reflect changes in priority.

**Why this priority**: Essential for flexibility and maintaining accuracy.

**Independent Test**: Can be tested by updating a task and verifying the changes via the list command.

**Acceptance Scenarios**:

1. **Given** task #1 exists, **When** I run `todo update 1 --title "New Title"`, **Then** task #1's title should be updated.
2. **Given** task #1 exist, **When** I run `todo update 1 --desc "New Desc" --due 2026-12-31`, **Then** both description and due date should be updated.

---

### Edge Cases

- **Invalid ID**: How does the system handle `todo done 999` when only 1 task exists? (Should show a descriptive error).
- **Malformed Date**: How does the system handle `todo add "Test" --due 2025-13-45`? (Should validate date format and show error).
- **Empty Title**: What happens if `todo add ""` is run? (Title should be mandatory).
- **Duplicate Tasks**: Should the system allow identical titles? (Phase I goal: Yes, identified by unique integer IDs).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST support a subcommand CLI: `add`, `list`, `done`, `delete`, `update`.
- **FR-002**: System MUST assign a unique integer ID to every todo item.
- **FR-003**: System MUST support optional descriptions and due dates (ISO format: YYYY-MM-DD).
- **FR-004**: System MUST allow filtering of the list by status: `all`, `todo`, `done`.
- **FR-005**: System MUST store data in-memory for Phase I (loss of data on exit is acceptable for now).
- **FR-006**: System MUST follow "Library-First" logic, where business rules are independent of the CLI code.
- **FR-007**: System MUST allow updating `title`, `description`, and `due_date` of an existing task.

### Key Entities

- **TodoItem**: Represents a single task.
    - Attributes: `id` (int), `title` (string), `description` (string), `status` (string/enum: TODO, DONE), `due_date` (date/string), `created_at` (datetime).
- **TodoLibrary**: The business logic container managing a collection of `TodoItem` entities.
- **StorageInterface**: Abstract interface for CRUD operations (In-memory implementation for Phase I).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A user can add, view, complete, and delete a task via CLI in under 30 seconds.
- **SC-002**: 100% of core business logic is covered by unit tests without invoking the CLI.
- **SC-003**: CLI provides descriptive error messages for invalid IDs or malformed dates.
- **SC-004**: Codebase adheres to PEP 8 and the Library-First principles defined in the Constitution.
