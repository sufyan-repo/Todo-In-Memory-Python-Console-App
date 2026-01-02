---
id: 0009
title: author-interactive-shell-spec
stage: spec
date: 2026-01-02
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-fix-inmemory-persistence
branch: 001-fix-inmemory-persistence
user: Orchestrator
command: /sp.specify
labels: [spec, phase-i, fix, shell]
links:
  spec: specs/001-fix-inmemory-persistence/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-fix-inmemory-persistence/spec.md
tests:
 - none
---

## Prompt

PHASE-I CRITICAL FIX (STRICT SCOPE — NO PHASE-II FEATURES)

Problem:
The Phase-I In-Memory Todo console application does not retain tasks between commands.
As a result:
- `add` works
- but `list` immediately shows "No tasks found"
- `update`, `done`, `delete` fail due to missing task state

This breaks:
- manual verification
- video demo recording
- hackathon judge expectations

STRICT RULES (MUST FOLLOW):
1. This is STILL PHASE-I.
2. ❌ DO NOT add file, JSON, database, or disk persistence.
3. ❌ DO NOT move to Phase-II features.
4. ✅ Stay fully compliant with Spec-Driven Development and Spec-Kit Plus.
5. ✅ No manual coding by the user.
6. All fixes must be spec-driven and recorded in PHRs.

REQUIRED FIX:
Fix the issue so that:
- A task added is visible when listing
- Update, done, undone, and delete work correctly
- Task state is preserved during verification

Allowed approach (choose ONE clean solution):
✔ Implement an interactive session / shell / REPL mode (e.g. `python -m src.todo shell`)
   where:
   - InMemoryStorage is instantiated once
   - User can run multiple commands sequentially
   - Tasks persist within the same session

EXPECTED OUTCOME:
1. User can run ONE command to start the app:
   `python -m src.todo shell`
2. Inside the session:
   - add task
   - list shows the task
   - update works
   - done / undone works
   - delete works
3. Phase-I requirements remain 100% intact.
4. README.md is updated with exact manual demo commands.
5. All changes are verified by actually running the app.

VERIFICATION REQUIREMENT (MANDATORY):
- YOU must run the application yourself.
- Continue fixing until the issue is fully resolved.
- When fixed, clearly confirm:
  ✅ “Phase-I In-Memory Task Visibility FIXED”

FINAL DELIVERABLES:
- Working interactive in-memory CLI
- Confirmation that the bug is fixed
- Exact commands I can run (step-by-step) to manually verify:
  add → list → update → done → undone → delete

## Response snapshot

Created a new specification for the Interactive Session Mode to fix the Phase-I in-memory persistence issue. The spec defines a new `shell` command that maintains a single process session with shared storage state.

## Outcome

- ✅ Impact: High - foundational fix for manual verification
- 🧪 Tests: n/a for spec phase
- 📁 Files: created specs/001-fix-inmemory-persistence/spec.md
- 🔁 Next prompts: /sp.plan
- 🧠 Reflection: REPL is the only valid Phase-I way to share in-memory state without disk IO.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a
