# Tasks: Interactive Session Mode

**Input**: Design documents from `/specs/001-fix-inmemory-persistence/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

## Phase 1: Foundational (Blocking Prerequisites)

**Purpose**: Infrastructure for the shell command

- [ ] T001 Implement `shell_handler` in `src/todo/cli.py` to manage the REPL loop
- [ ] T002 Update `main` in `src/todo/cli.py` to include the `shell` subparser
- [ ] T003 Update `src/todo/__main__.py` to call `cli.main` (should already be doing this, verify)

---

## Phase 2: User Story 1 - Single-Session Task Visibility (Priority: P1) 🎯 MVP

**Goal**: Allow adding and listing tasks in the same session

**Independent Test**: Run `python -m src.todo shell`, then `add "Test"`, then `list`.

- [ ] T004 [US1] Implement command parsing using `shlex.split` within `shell_handler`
- [ ] T005 [US1] Connect shell commands to existing library-backed handlers in `src/todo/cli.py`
- [ ] T006 [US1] Ensure `InMemoryStorage` instance is preserved across commands in the shell loop

---

## Phase 3: User Story 2 - Full Lifecycle in Shell (Priority: P1)

**Goal**: Support update, done, delete in shell

**Independent Test**: Perform full add->update->done->delete cycle in one session.

- [ ] T007 [US2] Verify `update` command handler works within shell context
- [ ] T008 [US2] Verify `done`/`undone` command handlers work within shell context
- [ ] T009 [US2] Verify `delete` command handler works within shell context

---

## Phase 4: User Story 3 - Session Termination (Priority: P2)

**Goal**: Graceful exit from shell

**Independent Test**: Type `exit` or `quit` or press Ctrl+D to exit.

- [ ] T010 [US3] Implement `exit` and `quit` command handlers in `shell_handler`
- [ ] T011 [US3] Add help text/usage info for the shell mode

---

## Phase 5: Verification & Documentation

- [ ] T012 Manual verification: Run `python -m src.todo shell` and execute the demo checklist
- [ ] T013 Update `README.md` with "Phase I In-Memory Demo" instructions
- [ ] T014 Run existing tests with `pytest` to ensure no regressions
