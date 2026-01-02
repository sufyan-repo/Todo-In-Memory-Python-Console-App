---
id: 3
title: Fix imports and setup package structure
stage: misc
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: default
command: pytest
labels: [imports, package, tests]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - pyproject.toml
  - src/__init__.py
  - src/todo/__init__.py
  - src/todo/__main__.py
  - src/todo/cli.py
  - src/todo/core.py
  - src/todo/storage.py
  - tests/unit/test_core.py
  - tests/unit/test_models.py
  - tests/unit/test_storage.py
  - tests/integration/test_cli.py
tests:
  - tests/unit/test_core.py
  - tests/unit/test_models.py
  - tests/unit/test_storage.py
  - tests/integration/test_cli.py
---

## Prompt

(Context implicitly handled: Fix ModuleNotFoundError and setup proper src package structure)

## Response snapshot

Fixed all `ModuleNotFoundError` by:
1. Creating `pyproject.toml` with `pytest` configuration and package discovery.
2. Adding `__init__.py` files to `src/` and `src/todo/`.
3. Updating all internal imports to follow the `from src.todo...` absolute import pattern.
4. Verified with `python -m src.todo --help` and successfully running all 13 tests.

## Outcome

- ✅ Impact: The application is now executable and testable as a proper Python package.
- 🧪 Tests: 13/13 passed.
- 📁 Files: Modified many files to correct imports; added 3 new configuration/init files.
- 🔁 Next prompts: Implement missing "mark incomplete" feature.
- 🧠 Reflection: Absolute imports starting from `src` are more robust for `python -m` execution.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a
