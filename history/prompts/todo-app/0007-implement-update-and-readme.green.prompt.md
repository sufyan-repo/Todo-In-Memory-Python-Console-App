---
id: 7
title: Implement Update Task command and Generate README
stage: green
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: todo-app
branch: master
user: default
command: pytest
labels: [feature, implementation, readme, compliance]
links:
  spec: /specs/todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - src/todo/core.py
  - src/todo/cli.py
  - tests/unit/test_core.py
  - tests/integration/test_cli.py
  - README.md
tests:
  - tests/unit/test_core.py
  - tests/integration/test_cli.py
---

## Prompt

(Context implicitly handled: Address compliance gaps - missing update command and README.md)

## Response snapshot

Implemented the missing "Update Task" command and generated documentation:
1. Added `update_task` to `TodoLibrary` with support for title, description, and due date.
2. Added `update` subcommand to CLI with corresponding `update_handler`.
3. Created comprehensive unit and integration tests (17 total tests passing).
4. Generated `README.md` with all Phase I required sections.

## Outcome

- ✅ Impact: Phase I now fully satisfies all hackathon requirements, including the explicit update feature and documentation.
- 🧪 Tests: 17/17 passed.
- 📁 Files: Modified core and CLI; added README.md.
- 🔁 Next prompts: Final verification of submission readiness.
- 🧠 Reflection: Ensuring symmetry in the CLI (add/update/delete) provides a much better user experience.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a
