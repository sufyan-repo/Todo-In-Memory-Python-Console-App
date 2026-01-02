# Implementation Tasks: Todo Console Application (Phase I)

**Feature**: `todo-app` | **Branch**: `001-todo-app-core` | **Plan**: `/specs/todo-app/plan.md`

## Overview
This task list breaks down the implementation of the Phase I in-memory Todo application into testable units following the library-first architecture.

---

## 1. Foundation & Models
Infrastructure for data representation and storage contracts.

- [ ] **Task 1: Define Domain Models & Enums**
  - **Path**: `src/todo/models.py`
  - **Acceptance Criteria**:
    - [ ] `Status` enum with `TODO` and `DONE`.
    - [ ] `TodoItem` frozen dataclass with `id`, `title`, `description`, `status`, `due_date`, and `created_at`.
    - [ ] Unit tests in `tests/unit/test_models.py` verifying instantiation and immutability.

- [ ] **Task 2: Define Storage Interface**
  - **Path**: `src/todo/storage.py`
  - **Acceptance Criteria**:
    - [ ] `StorageInterface` abstract base class with methods: `save`, `get`, `list`, `delete`.
    - [ ] In-memory implementation `InMemoryStorage` using a dictionary.
    - [ ] Auto-incrementing ID logic within the storage implementation.
    - [ ] Unit tests in `tests/unit/test_storage.py` for CRUD operations.

---

## 2. Core Business Logic (Library-First)
The engine of the application, independent of any interface.

- [ ] **Task 3: Implement TodoLibrary**
  - **Path**: `src/todo/core.py`
  - **Acceptance Criteria**:
    - [ ] `TodoLibrary` class accepting an injected `StorageInterface`.
    - [ ] `add_task(title, description, due_date)` method returns created `TodoItem`.
    - [ ] `complete_task(task_id)` method toggles status to `DONE`.
    - [ ] `remove_task(task_id)` method returns bool success.
    - [ ] `list_tasks(filter_status)` method returns filtered list.
    - [ ] Unit tests in `tests/unit/test_core.py` using a mock or real `InMemoryStorage`.

---

## 3. CLI Layer & Entry Points
The console interface and application wiring.

- [ ] **Task 4: Implement CLI Parser & Handlers**
  - **Path**: `src/todo/cli.py`
  - **Acceptance Criteria**:
    - [ ] `argparse` configuration for subcommands: `add`, `list`, `done`, `delete`.
    - [ ] Command handlers mapping CLI arguments to `TodoLibrary` calls.
    - [ ] Human-readable formatting of outputs to stdout.
    - [ ] Error handling for invalid inputs (e.g., non-existent IDs, bad dates).

- [ ] **Task 5: Application Entry Point**
  - **Path**: `src/todo/__main__.py`
  - **Acceptance Criteria**:
    - [ ] Wire up `InMemoryStorage` -> `TodoLibrary` -> `cli.main()`.
    - [ ] Verify `python -m todo --help` works.

---

## 4. Integration & Validation
Ensuring the system works as a whole.

- [ ] **Task 6: CLI Integration Tests**
  - **Path**: `tests/integration/test_cli.py`
  - **Acceptance Criteria**:
    - [ ] End-to-end tests running the CLI via subprocess or `pytest` monkeypatch.
    - [ ] Scenario: Add a task, list it, mark it done, list again, delete it.
    - [ ] Scenario: Error reporting for invalid commands.

---

## Invariants & Constraints
- Python 3.13 standard library only.
- 100% test coverage for `core.py` and `storage.py`.
- No file creation or database connections.
- All CLI output must be plain text.
