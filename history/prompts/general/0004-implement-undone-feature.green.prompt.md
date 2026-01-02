---
id: 4
title: Implement Mark Incomplete (undone) feature
stage: green
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: default
command: pytest
labels: [feature, cli, core]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - src/todo/core.py
  - src/todo/cli.py
  - tests/unit/test_core.py
  - tests/integration/test_cli.py
tests:
  - tests/unit/test_core.py
  - tests/integration/test_cli.py
---

## Prompt

(Context implicitly handled: Implement "mark task incomplete" to satisfy Phase I requirements)

## Response snapshot

Implemented "Mark Incomplete" feature:
1. Added `reopen_task` method to `TodoLibrary` in `core.py`.
2. Added `undone` command and `undone_handler` to `cli.py`.
3. Updated unit and integration tests to verify the new functionality.
4. All 14 tests passing.

## Outcome

- ✅ Impact: Satisfied the last remaining Phase I requirement (mark incomplete).
- 🧪 Tests: 14/14 passed.
- 📁 Files: Modified core.py, cli.py, and test files.
- 🔁 Next prompts: Final verification and submission.
- 🧠 Reflection: Adding the 'undone' command makes the CLI symmetrical with 'done'.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a
