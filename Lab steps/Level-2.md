# Level 2 — Copilot Chat & Prompting (Python)
_For repo: **Isaacamosu/Copilot-Labs-Python-Revised**_

This lab extends Level 1 with **Chat-driven changes**, **role prompting**, **multi-turn edits**, and **auto-fix loops**—still Python-only.

---

## Goals
- Use **Copilot Chat** to explain, summarize, and propose diffs.
- Apply a **role prompt** to get focused, opinionated changes.
- Add a small feature with **diff-only** responses and tests.
- Practice **/fix** loops to reach green quickly.

---

## Pre-requisites
- Completed **Level 1** (repo open, tests runnable).
- VS Code with Copilot + Copilot Chat (or Codespaces).

---

## 1) Warm-up: Explain & summarize
Open **Copilot Chat** (workspace scope) and run:

```
Explain src/lab/validators.py in 5 bullets a new teammate would understand. 
Call out data validation and error cases.
```

Then:

```
List potential edge cases for parse_date_fr and which ones need tests.
```

Capture 1–2 ideas and add tests in `tests/test_validators.py`. Run `pytest -q`.

---

## 2) Role prompting for focused changes
With **`src/lab/validators.py`** open (so it’s in context), ask Chat:

```
Act as a senior Python engineer. Improve data validation for parse_date_fr:
- reject blank or malformed dates with ValueError using human-readable messages
- accept leading/trailing whitespace around the input
Provide a unified diff for src/lab/validators.py only.
```

Apply the patch and run:
```bash
pytest -q
```

If anything fails, ask:
```
/fix Make the minimal code changes so tests pass. Show diff only.
```

---

## 3) Add a small feature via Chat (multi-turn)
Goal: add `is_weekend(date: datetime.date) -> bool` and expose a convenience wrapper that accepts a string in `dd/mm/yyyy`.

Prompt:
```
Add two functions:
1) is_weekend(d: datetime.date) -> bool
2) is_weekend_str(text: str) -> bool that uses parse_date_fr internally
- Validate input; raise ValueError on invalid strings
- Add tests in tests/test_validators.py for both happy and sad paths
Provide diffs only.
```

Apply and run:
```bash
pytest -q
```

---

## 4) Next Edit Suggestions (nudge it)
Turn on **Next Edit Suggestions** (Settings → search for it). Now add an optional flag to `is_weekend_str(text, monday_is_weekend=False)`. Accept the sensible follow-up edits.

Run `pytest -q` again.

---

## 5) CI polish (optional)
Open `.github/workflows/python-ci.yml` and ask:

```
Add pip caching and a matrix for Python 3.10 and 3.11. Keep steps minimal.
```

Review the proposed diff and commit if acceptable.

---

## 6) Wrap-up checkpoint
- [ ] Chat produced clear explanations and edge cases  
- [ ] Role prompt yielded focused, opinionated diffs  
- [ ] Feature added with tests; all green  
- [ ] (Optional) CI improvements merged

---

## Troubleshooting
- **Chat can’t find files?** Ensure you opened the folder at repo root in VS Code.
- **Imports failing in tests?** Confirm package layout and imports (`from src.lab.validators import ...`), add `__init__.py` files if missing.
- **Inconsistent diffs?** Ask Chat for **“unified diff only”** and ensure the target path matches your tree.
