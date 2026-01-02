# Implementation Plan: Interactive Session Mode

**Branch**: `001-fix-inmemory-persistence` | **Date**: 2026-01-02 | **Spec**: [specs/001-fix-inmemory-persistence/spec.md]
**Input**: Feature specification from `/specs/001-fix-inmemory-persistence/spec.md`

## Summary

The goal is to fix the Phase-I in-memory persistence issue where tasks are lost between isolated CLI command executions. The solution is to implement an interactive session (REPL) mode. This mode will allow the application to instantiate the `InMemoryStorage` once and reuse it across multiple user commands within a single process lifespan.

Technical approach:
- Use `cmd.Cmd` or a simple `while True` loop in `src/todo/cli.py` to handle the REPL.
- Integrate with `shlex.split` for robust parsing of command arguments within the shell.
- Reuse existing subcommand handlers from the current `argparse` implementation.
- Update `__main__.py` to provide a way to enter `shell` mode.

## Technical Context

**Language/Version**: Python 3.13
**Primary Dependencies**: None (Standard Library only - `argparse`, `shlex`, `datetime`, `enum`, `dataclasses`)
**Storage**: In-memory (`InMemoryStorage`)
**Testing**: `pytest`
**Target Platform**: Windows/Linux/macOS (Console)
**Project Type**: Single project (CLI/Library)
**Performance Goals**: Sub-second responsiveness for local CLI operations.
**Constraints**: No disk IO/persistence (RAM only).
**Scale/Scope**: Single-user interactive session.

## Constitution Check

- **Library-First**: ✅ Reusing existing `TodoLibrary` and `InMemoryStorage`.
- **CLI-Driven**: ✅ Adding `shell` command to existing CLI.
- **Persistence-Agnostic**: ✅ Storage interface remains unchanged.
- **SDD**: ✅ Follows Spec->Plan->Tasks.

## Project Structure

### Documentation (this feature)

```text
specs/001-fix-inmemory-persistence/
├── plan.md              # This file
├── tasks.md             # Implementation tasks
└── spec.md              # Feature specification
```

### Source Code (repository root)

```text
src/
└── todo/
    ├── __init__.py
    ├── __main__.py      # Entry point (needs update to route to shell)
    ├── cli.py           # CLI logic (needs new shell loop)
    ├── core.py          # Business logic (unchanged)
    ├── models.py        # Data models (unchanged)
    └── storage.py       # In-memory storage (unchanged)

tests/
├── integration/
│   └── test_cli.py      # Integration tests (needs shell tests)
└── unit/
    ├── test_core.py
    └── test_storage.py
```

**Structure Decision**: No change to directory structure. Modifications limited to `cli.py` and `__main__.py`.

## Technical Implementation Details

### Interactive Shell Design
- Prompt: `todo> `
- Commands: `add`, `list`, `done`, `undone`, `update`, `delete`, `exit`, `quit`, `help`.
- Execution: Each input line is split by `shlex.split`, then passed through a local parser that maps to the existing library-backed handlers.

### Shared State
- The `TodoLibrary` instance (with its `InMemoryStorage`) will be created once before entering the loop.
- All handlers will receive this same instance.

## Risks & Mitigations
- **Argument Parsing**: Using `argparse` inside a loop can be tricky due to `SystemExit` on errors or `-h`.
  - *Mitigation*: Wrap subparser execution in try-except or use a separate minimalist parser for the shell that calls the library methods directly, reusing the formatting logic.
- **Complexity**: REPL adds a new interaction layer.
  - *Mitigation*: Keep the shell logic as thin as possible, delegating all work to existing handlers.
