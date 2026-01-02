# Todo Console Application (Phase I)

A simple, library-first Python console application for managing todo tasks in-memory. This project follows **Spec-Driven Development (SDD)** and **Spec-Kit Plus** standards.

## Phase I Overview
Phase I implements the core "Basic Level" features of the Todo application. The architecture prioritizes separation of business logic from the CLI interface, using an abstract storage interface to remain persistence-agnostic.

**Note on Persistence**: As an in-memory application, state is lost between process executions. To perform sequential operations (e.g., adding then listing), use the **Interactive Shell**.

## Required Features (Basic Level)
The following 5 core features are fully implemented:
1. **Add Task**: Create new tasks with a title, description, and optional due date.
2. **List/View Tasks**: View all tasks in a formatted table, with filtering by status.
3. **Update Task**: Modify the title, description, or due date of existing tasks.
4. **Delete Task**: Remove tasks from the list by their unique ID.
5. **Mark Complete/Incomplete**: Toggle the completion status of tasks.

## Interactive Shell (Persistent Session)
To maintain task state for verification or complex workflows, use the interactive shell:

```bash
python -m src.todo shell
```

**Step-by-Step Demo within Shell:**
1. `add "Buy Milk" --desc "Test description"`
2. `list` (Shows the task with ID: 1)
3. `update 1 --title "Buy Almond Milk"`
4. `list` (Shows updated title)
5. `done 1`
6. `list` (Shows status: DONE)
7. `undone 1`
8. `list` (Shows status: TODO)
9. `delete 1`
10. `list` (Shows "No tasks found")
11. `exit`

## CLI Usage (Stateless)
Run the application as a Python module for single, stateless operations:
```bash
python -m src.todo [command] [args]
```

### Commands

| Command | Description | Example |
|---------|-------------|---------|
| `add` | Add a new task | `python -m src.todo add "Buy Milk" --desc "Grocery store" --due 2026-01-01` |
| `list` | List all tasks | `python -m src.todo list --status todo` |
| `update`| Update a task | `python -m src.todo update 1 --title "New Title" --due 2026-12-31` |
| `done`  | Mark as done | `python -m src.todo done 1` |
| `undone`| Mark as todo | `python -m src.todo undone 1` |
| `delete`| Delete a task | `python -m src.todo delete 1` |

## Technical Implementation
- **Language**: Python 3.13
- **Standards**: PEP 8, Dataclasses, Type Hinting
- **Architecture**: Library-First Core + Argparse CLI
- **Storage**: In-memory (transient)
- **Testing**: Pytest (Unit and Integration)

## Spec-Driven Development (SDD)
This project was built using SDD principles. Every feature started with a **Specification**, followed by an **Architectural Plan** and a **Task List** before implementation. All changes and decisions are recorded in **Prompt History Records (PHRs)** located in `history/prompts/`.

---
🤖 Generated with [Claude Code](https://claude.com)
