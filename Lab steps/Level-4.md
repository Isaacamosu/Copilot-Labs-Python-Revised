# Level 4 — Copilot **Agent Mode** (Python, end-to-end feature)
_For repo: **Isaacamosu/Copilot-Labs-Python-Revised**_

Build and validate a small feature **autonomously** with Copilot **Agent Mode** in VS Code. The agent will plan, edit files, run tests, and summarize changes. This level is additive to Level 1 (completions + “simple documentation comment”), Level 2 (Chat & prompting), and Level 3 (PR Code Review).

---

## Goals
- Use **Agent Mode** to implement a feature with **minimal manual typing**.
- Have the agent **run tests**, **fix failures**, and **summarize** the diff.
- Keep everything **Python-only** (no Node/npm).

---

## Pre-reqs
- Completed Level 1 & 2 (you should have `src/lab/validators.py` and `tests/test_validators.py`).
- VS Code **Insiders** + **GitHub Copilot** extension with **Agent Mode** enabled.
- Python 3.10+ locally, or **Codespaces** (recommended).

> If your repo is missing the `src/lab` structure, create it now:
> ```bash
> mkdir -p src/lab tests
> printf "" > src/__init__.py
> printf "" > src/lab/__init__.py
> ```

---

## 1) Open the key files
Open these files side-by-side so the agent has context:
- `src/lab/validators.py` (your Level-1 work)
- `tests/test_validators.py` (or create it if missing)

---

## 2) Paste this **Agent Mode** kickoff prompt
> Paste into **Copilot Chat** with Agent Mode selected.

```
You are in Agent Mode. Implement and validate a new feature end-to-end in this Python repo.

### Success criteria (all required)
1) Add `is_weekend(d: datetime.date) -> bool` and `is_weekend_str(text: str) -> bool` in src/lab/validators.py.
   - `is_weekend_str` must parse `dd/mm/yyyy` using our existing date parsing helper (`parse_date_fr`); raise ValueError on invalid input.
2) Create/extend tests in tests/test_validators.py to cover happy and sad paths for both functions.
3) Run tests and make them pass (adjust code and/or tests minimally).
4) Summarize all changes as a short PR description with bullet points + risks.
5) Ask before executing any terminal command; show the plan first. Use cross-platform commands.

### Constraints
- Keep code small and explicit; prefer stdlib.
- Unified diff output for file edits.
- Don’t introduce new external dependencies.

### Helpful paths
- Code: src/lab/validators.py
- Tests: tests/test_validators.py

### After tests pass
- Offer to create a new git branch, commit, and (optionally) push.
```
---

## 3) Approve the plan + commands
The agent should propose steps like:
- Editing `validators.py`
- Adding/extending tests
- Running `pytest -q`

**Approve** each command it proposes. If a step fails, let the agent iterate (it will usually fix and re-run).

---

## 4) Nudge the agent (if needed)
If it gets stuck or too verbose, give a tiny nudge:
```
/fix Keep changes minimal and aligned with the tests. Show diff only.
```
Or:
```
Tighten error messages for invalid dates (human-readable). Diff only.
```

---

## 5) Manual verification
```bash
pytest -q
```
If green, great. If red:
```
/fix Make the smallest changes to reach green. Show diff only.
```

---

## 6) Optional: branch + commit + PR
Ask the agent:
```
Create a branch `feat/agent-mode-weekend`, commit changes with a clear message, and provide the exact commands to push and open a PR (if gh not available, give manual steps).
```
Then open the PR and (optionally) run **Level 3** again to see Copilot’s PR review on this feature.

---

## Stretch ideas (pick one)
- Add `next_weekday(date) -> date` and tests.
- Add an optional flag to `is_weekend_str(text, monday_is_weekend=False)`, then accept **Next Edit Suggestions**.
- Ask the agent to generate a short `README-Agent-Mode.md` explaining the feature and tests.

---

## Wrap-up checklist
- [ ] Agent Mode implemented 2 functions with tests
- [ ] Agent Mode executed tests and iterated to green
- [ ] Diff summary/PR description captured
- [ ] (Optional) Branch pushed and PR opened
```

---

# ✅ Cross-check vs MOAW Step-1 focus
Your Level-1 guide already mirrors Step-1 themes such as **“simple documentation comment”**, inline completions, **Next Edit Suggestions**, **pytest tests**, and a **minimal CI**. Levels 2–4 build on that foundation without conflicting changes. If any attendee only completes Level-1, they still fully cover the Step-1 learning targets.
