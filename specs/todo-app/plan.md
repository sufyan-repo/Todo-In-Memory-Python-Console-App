# Implementation Plan: Todo Console Application (Phase I)

**Branch**: `001-todo-app-core` | **Date**: 2025-12-31 | **Spec**: `/specs/todo-app/spec.md`
**Input**: Feature specification from `/specs/todo-app/spec.md`

## Summary

The goal is to implement a Phase I Todo application featuring a library-first architecture with a subcommand-based CLI. Phase I will focus on in-memory storage for core CRUD operations (Add, List, Done, Delete) and basic filtering by status and due dates. The technical approach involves using Python 3.13 dataclasses for domain models, an abstract storage interface to ensure persistence agnosticism (Constitution Principle III), and a modular CLI layer using `argparse`.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (Standard Library only)
**Storage**: In-memory (Python dictionary-based storage module)
**Testing**: pytest (Unit and Integration)
**Target Platform**: Cross-platform (Windows/Linux/macOS) console
**Project Type**: Single project (Library + CLI)
**Performance Goals**: Sub-100ms response time for all CLI commands
**Constraints**: In-memory only (no file I/O for Phase I)
**Scale/Scope**: Support for ~1000 tasks in-memory

## Constitution Check

| Principle | Check | Status |
|-----------|-------|--------|
| I. Library-First Logic | Core logic exists in `lib/` independent of CLI | ✅ |
| II. CLI-Driven Interface | Subcommand-based interaction with stdout/stderr | ✅ |
| III. Persistence-Agnostic | Abstract storage interface injected into library | ✅ |
| IV. SDD Disciplines | Spec -> Plan -> Tasks -> PHR flow followed | ✅ |
| V. Observability & Simplicity | Descriptive errors, simple data structures | ✅ |

## Project Structure

### Documentation

```text
specs/todo-app/
├── spec.md              # Requirements
├── plan.md              # This file
└── tasks.md             # Implementation tasks
```

### Source Code

```text
src/
├── todo/
│   ├── __init__.py
│   ├── __main__.py      # CLI entry point
│   ├── cli.py           # CLI parser and handlers
│   ├── core.py          # Library-first business logic (TodoLibrary)
│   ├── models.py        # TodoItem dataclass and Status enum
│   └── storage.py       # Storage interface and In-memory implementation
```

### Tests

```text
tests/
├── unit/
│   ├── test_core.py     # Business logic tests
│   ├── test_models.py   # Model validation tests
│   └── test_storage.py  # Storage implementation tests
└── integration/
    └── test_cli.py      # End-to-end CLI flow tests
```

**Structure Decision**: Standard single-package Python structure. The `todo` package contains both library and CLI, with clear separation of concerns in modules.

## Data Model

- **Status (Enum)**: `TODO`, `DONE`
- **TodoItem (Dataclass)**:
    - `id: int`
    - `title: str` (mandatory)
    - `description: str` (optional)
    - `status: Status` (default: TODO)
    - `due_date: Optional[date]` (optional)
    - `created_at: datetime`

## Interface Contracts (Simplified)

### StorageInterface
- `save(item: TodoItem) -> TodoItem`
- `get(id: int) -> Optional[TodoItem]`
- `list(status: Optional[Status] = None) -> List[TodoItem]`
- `delete(id: int) -> bool`

### TodoLibrary
- `add_task(title: str, desc: str, due: date) -> TodoItem`
- `complete_task(id: int) -> TodoItem`
- `reopen_task(id: int) -> TodoItem`
- `update_task(id: int, title: Optional[str], desc: Optional[str], due: Optional[date]) -> TodoItem`
- `remove_task(id: int) -> bool`
- `list_tasks(status: str) -> List[TodoItem]`

## Risk Analysis

1. **Memory Volatility**: Data is lost on exit.
   - *Mitigation*: Planned for Phase II. User informed via spec.
2. **CLI Parsing Complexity**: `argparse` subcommands can be verbose.
   - *Mitigation*: Centralize parser logic in `cli.py` with specific handlers.
3. **Date Handling**: Malformed ISO dates from CLI.
   - *Mitigation*: Robust validation in `cli.py` before passing to `core.py`.

## ADR Suggestions

📋 Architectural decision detected: Abstract Storage Interface for In-Memory Persistence.
Document reasoning and tradeoffs? Run `/sp.adr storage-interface-pattern`
