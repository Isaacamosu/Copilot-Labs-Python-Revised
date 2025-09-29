# Level 3 — Copilot Code Review (Pull Requests, Python)
_For repo: **Isaacamosu/Copilot-Labs-Python-Revised**_

This step turns your Level-1/2 work into a **Pull Request (PR) workflow** that showcases **GitHub Copilot Code Review** giving inline AI comments and suggested diffs. It’s 100% Python—no Node/npm needed.

> **If Copilot Code Review isn’t enabled in your org**, you can still run the flow: open a PR and ask in the PR comments, “**@copilot Review this PR for security, performance, and API design. Propose patches as diffs.**”

---

## Goals
- Create a **PR with intentionally naive code** for Copilot to critique.
- Let Copilot propose **inline patches**; apply and iterate to green.
- Add/expand **pytest** tests to prove behavior.
- (Optional) Ensure **CI** runs on PRs.

---

## Pre-requisites
- Completed Level 1 (validators + tests) and Level 2 (chat/prompting).
- Repo cloned and opened at the root in VS Code (or Codespaces).
- `pytest` works locally (or via Codespaces).

Optional but recommended:
- A GitHub repo with **Actions** enabled.
- **Copilot Code Review** enabled for your org/repo; otherwise use the PR comment fallback above.

---

## 1) Create a feature branch
```bash
git checkout -b feat/copilot-review-demo
```

---

## 2) Add an intentionally naive function (ripe for review)
We’ll add a function with a few common pitfalls (over-permissive logic, unsanitized regex, logging raw input, swallowing errors). This keeps the demo **safe** but still gives Copilot something meaningful to fix.

Open **`src/lab/strings.py`** and append:

```python
# --- INTENTIONALLY NAIVE FOR DEMO ---
def search_names(names: list[str], q: str | None):
    """Return matching names based on q (case-insensitive).
    NOTE: This implementation is intentionally naive for the Code Review lab.
    """
    # Raw query logging (privacy/noise risk)
    print("query:", q)

    # If q is missing/blank, return everything (usually not desired)
    if not q or q.strip() == "":
        return names

    # Using unsanitized regex can cause errors / performance problems
    import re
    try:
        rx = re.compile(q, re.IGNORECASE)
        return [n for n in names if rx.search(n)]
    except Exception:
        # Swallowing exceptions but returning success is poor API behavior
        return []
```

Commit your change:
```bash
git add -A
git commit -m "feat: naive search_names for Copilot Code Review demo"
```

---

## 3) Open a PR
Push the branch and open a PR. With GitHub CLI:
```bash
git push -u origin feat/copilot-review-demo
gh pr create --fill --title "feat: naive search_names demo"   --body "Adds an intentionally naive search_names function for Copilot Code Review demo."
```
Without CLI, push then use the **Compare & pull request** button in GitHub’s web UI.

---

## 4) Let Copilot review and propose patches
Open the PR and wait for **Copilot** to add inline AI comments and suggested diffs.

**Typical flags to highlight:**
- Logging raw input (`print("query:", q)`) → consider structured/scrubbed logging or remove it.
- Returning **all items** on empty `q` → often incorrect; should treat as **invalid input**.
- **Unsanitized regex** usage for matching → prefer a safe **substring** approach or pre-validate patterns.
- Swallowing exceptions and still returning success → return a clear error or raise.
- Missing tests for edge cases (empty `q`, invalid regex-like strings, partial matches).

Click **Apply suggestion** where appropriate and commit the patch(es). If your environment allows **Re-review**, click it to get a second pass.

> **Fallback (if integrated review isn’t available):** In PR comments, ask  
> “**@copilot Review this PR for security, performance, and API design. Propose concrete patches as diffs.**”

---

## 5) Add tests with Copilot (pytest)
Create **`tests/test_strings_search.py`** and seed with hints, then let Copilot complete:

```python
import pytest
from src.lab.strings import search_names

def test_empty_query_returns_error_or_empty_list():
    # Depending on how you (or Copilot) fix the behavior, assert the chosen contract.
    # Option A: raise ValueError on empty q
    # Option B: return []
    pass

def test_partial_matches_case_insensitive():
    names = ["Alice", "ALAN", "Bob", "Aaliyah"]
    result = search_names(names, "al")
    assert set(result) == {"Alice", "ALAN", "Aaliyah"}

def test_handles_regex_like_input_safely():
    names = ["(alpha)", "*beta*", "gamma"]
    # The naive regex version might crash on patterns like "(*"
    # The fixed version should handle such inputs safely (no exceptions).
    result = search_names(names, "(*")
    # Expect either [] or a defined safe behavior
    assert isinstance(result, list)
```

Run tests:
```bash
pytest -q
```

If red, use Copilot Chat (workspace scope):
```
/fix Make minimal safe changes so tests pass. Prefer substring matching over unsanitized regex. Show diff only.
```

Commit & push, then go back to the PR to see any **new Copilot review** comments.

---

## 6) (Optional) Ensure CI runs on PRs
If your repo lacks CI, add **`.github/workflows/python-ci.yml`**:

```yaml
name: Python CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install deps
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt || true
          pip install pytest
      - name: Run tests
        run: pytest -q
```

Commit & push, then revisit the PR to see the CI run.

---

## 7) Wrap-up checklist
- [ ] PR opened with **intentionally naive** change  
- [ ] Copilot added **inline comments** and **patch suggestions**  
- [ ] You applied suggestions and **iterated to green** with tests  
- [ ] (Optional) CI green on the PR

---

## Troubleshooting
- **No AI comments?** Feature may be disabled; use the PR comment fallback with **@copilot**.
- **Tests can’t import module?** Verify paths (`from src.lab.strings import search_names`) and that your editor opened the repo **root**.
- **Regex runtime errors?** Favor **substring** logic for this lab to keep behavior safe/deterministic.
- **CI failures?** Open the Actions log, copy the error into Copilot Chat, and ask for a **diff-only fix**.
