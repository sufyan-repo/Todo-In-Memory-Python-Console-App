<!--
Sync Impact Report
- Version change: none -> 1.0.0
- List of modified principles:
  - PRINCIPLE_1: Library-First Logic (New)
  - PRINCIPLE_2: CLI-Driven Interface (New)
  - PRINCIPLE_3: Persistence-Agnostic (New)
  - PRINCIPLE_4: SDD Disciplines (New)
  - PRINCIPLE_5: Observability & Simplicity (New)
- Added sections: Core Principles, Technical Standards, Development Workflow
- Removed sections: N/A
- Templates requiring updates (✅ updated):
  - D:\Todo_console_app\.specify\templates\plan-template.md ✅
  - D:\Todo_console_app\.specify\templates\spec-template.md ✅
  - D:\Todo_console_app\.specify\templates\tasks-template.md ✅
- Follow-up TODOs: none
-->
# Todo Console App Constitution

## Core Principles

### I. Library-First Logic
The core "Todo" logic must reside in a standalone, framework-agnostic library. The application's business rules (adding, listing, deleting todos) must be independently testable without requiring a CLI or file system.

### II. CLI-Driven Interface
The primary interface for Phase I is a command-line interface. Interaction follows the standard Unix pattern: stdin/args for input, stdout for successful results, and stderr for errors. Human-readable text is the default output format.

### III. Persistence-Agnostic
While Phase I use in-memory storage, the architecture must allow for trivial swapping to a file-based or database-backed storage in Phase II. Use dependency injection or interface patterns to decouple business logic from storage implementations.

### IV. SDD Disciplines
Spec-Driven Development is non-negotiable. No code shall be written before a specification, architectural plan, and task list (with test cases) are verified. Every user interaction must be captured in a PHR.

### V. Observability & Simplicity
The codebase must remain simple (YAGNI). Errors must be descriptive and actionable. Use structured approaches to logging and error codes to ensure the application is easy to debug.

## Technical Standards

- **Language**: Python 3.13
- **Imports**: Use explicit package-relative or absolute imports (e.g., `from src.todo...`) ensuring compatibility with `python -m src.todo`.
- **Testing**: Pytest for unit and integration tests.
- **Code Style**: PEP 8 compliance.
- **Documentation**: Inline docstrings and Markdown-based SDD artifacts.

## Development Workflow

1. **Clarify**: Respond to user intent with clarifying questions.
2. **Specify**: Author the feature specification.
3. **Plan**: Design the architecture and record ADRs if needed.
4. **Task**: Breakdown work into testable tasks.
5. **Implement**: Execute tasks using Red-Green-Refactor.
6. **Record**: Generate PHRs for every cycle.

## Governance

This constitution supersedes all other development practices in this project. Amendments require a version bump and updates to all dependent SDD templates (`.specify/templates/`). Compliance is verified during every task cycle.

**Version**: 1.1.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01
