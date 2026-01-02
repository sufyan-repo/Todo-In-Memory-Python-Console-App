# Feature Specification: Interactive Session Mode

**Feature Branch**: `001-fix-inmemory-persistence`
**Created**: 2026-01-02
**Status**: Draft
**Input**: User description: "Fix Phase-I in-memory persistence issue by adding an interactive shell command to allow sequential task operations in a single process session."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Single-Session Task Visibility (Priority: P1)

As a user, I want to enter an interactive session where I can add a task and immediately list it, so that I can manage my todos without losing data between commands while using in-memory storage.

**Why this priority**: Directly solves the core persistence problem for Phase-I in-memory storage.

**Independent Test**: Start the shell, add a task, run `list`, and verify the task is present.

**Acceptance Scenarios**:

1. **Given** the app is started in shell mode, **When** I run `add "Task 1"`, **Then** the task should be saved in the session.
2. **Given** a task was added in the current session, **When** I run `list`, **Then** Task 1 should be visible in the output.

---

### User Story 2 - Full Lifecycle in Shell (Priority: P1)

As a user, I want to perform all CRUD operations (update, done, delete) within a single interactive session, so that I can verify the full application functionality.

**Why this priority**: Essential for manual verification and demos.

**Independent Test**: Within one shell session, perform add -> list -> update -> done -> delete.

**Acceptance Scenarios**:

1. **Given** Task 1 exists in the session, **When** I run `update 1 --title "Updated"`, **Then** the title should be changed and visible in `list`.
2. **Given** Task 1 is updated, **When** I run `done 1`, **Then** its status should change to DONE.
3. **Given** Task 1 is DONE, **When** I run `delete 1`, **Then** it should be removed from the session.

---

### User Story 3 - Session Termination (Priority: P2)

As a user, I want to exit the interactive session gracefully, acknowledging that data will be lost upon exit (per Phase-I constraints).

**Why this priority**: Good UX for session-based applications.

**Independent Test**: Use `exit` or `quit` command to leave the shell.

**Acceptance Scenarios**:

1. **Given** I am in a shell session, **When** I type `exit`, **Then** the application should terminate.

---

### Edge Cases

- **Command Syntax Errors**: What happens if the user types a malformed command in the shell? (Should show usage error but KEEP session alive).
- **Empty Input**: What happens if the user presses Enter without typing? (Should show a new prompt without error).
- **Control-C / Control-D**: How should the system handle interrupt signals? (Should exit gracefully).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a `shell` subcommand to start the interactive mode.
- **FR-002**: System MUST instantiate exactly ONE `InMemoryStorage` for the duration of the shell session.
- **FR-003**: System MUST support all existing Phase-I commands (`add`, `list`, `done`, `undone`, `update`, `delete`) within the shell.
- **FR-004**: System MUST maintain the command prompt (e.g., `todo> `) until the user exits.
- **FR-005**: System MUST NOT save data to disk (stay in RAM per Phase-I).

### Key Entities

- **REPL Loop**: The interactive loop responsible for reading input, parsing subcommands, and executing handlers.
- **Session State**: The single `InMemoryStorage` instance shared across all commands in the loop.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A user can add a task and list it in the same shell session with 100% success.
- **SC-002**: Manual verification of add->list->update->done->delete is possible in under 60 seconds.
- **SC-003**: No data is persisted to disk after the shell exits (verified by absence of DB/JSON files).
- **SC-004**: README.md updated with clear instructions for starting and using the shell mode.
