# Level 1 — Copilot Code Completion (Python)
_For repo: **Isaacamosu/Copilot-Labs-Python-Revised**_

This lab mirrors the MOAW Step-1 flow (completions, “simple documentation comment”, next-edit suggestions, writing tests, and a tiny CI). It’s tailored to your Python repo so participants can run everything without Node/npm.

---

## Goals
By the end of Level 1, participants can:
- Use **inline completions** effectively (accept, cycle, trigger).
- Drive code from **natural-language comments/docstrings**.
- Enable **Next Edit Suggestions** and act on follow-ups.
- Generate **pytest** tests with Copilot and iterate to green.
- (Optional) Add a **Python CI** workflow for PRs.

---

## Pre-requisites
- **GitHub Copilot** enabled on the participant’s account/org.
- **VS Code** with **GitHub Copilot** + **Copilot Chat** extensions (or Codespaces).
- **Python 3.10+** (local) _or_ GitHub **Codespaces** (no local setup).

---

## Get the repo
```bash
# Fork first (recommended), then:
git clone https://github.com/<you>/Copilot-Labs-Python-Revised.git
cd Copilot-Labs-Python-Revised
code .
```

### Option A — Codespaces (recommended, no local installs)
1. In GitHub, click **Code → Codespaces → Create codespace**.  
2. If you prefer desktop features (Agent Mode/Chat panel), choose **Open in VS Code**.  
3. Sign in to GitHub inside VS Code so Copilot is active.

### Option B — Local Python
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt || pip install pytest
```

> If your repo doesn’t yet have a Python skeleton, create the folders now:
> ```bash
> mkdir -p src/lab tests .github/workflows
> printf "" > src/__init__.py
> printf "" > src/lab/__init__.py
> ```

---

## Quick Copilot keyboard cheatsheet (VS Code)
- **Accept suggestion:** `Tab`
- **Dismiss:** `Esc`
- **Trigger suggestion:** `Alt+\` (macOS: `Option+\`)
- **Next/Previous alternative:** `Alt+]` / `Alt+[` (macOS: `Option+]` / `Option+[`) 
- **Accept next word:** `Ctrl+→` (macOS: `Cmd+→`)

---

## 1) “Simple documentation comment” → function (warm-up)
Create a new file: **`src/lab/validators.py`** and add a short natural-language comment at the top:

```python
# validate a date string in dd/mm/yyyy format and return a datetime.date (raise ValueError on invalid)
```

Now start the function signature and let Copilot finish:

```python
def parse_date_fr(text: str) -> ...
```

**Tips**
- Keep the **comment concise** and **specific** (format, return type, error behavior).
- If the first suggestion isn’t ideal, **cycle** alternatives (see keys above) or tweak the comment.

---

## 2) More completions from comments
In **`src/lab/validators.py`**, add more short prompts and start the signatures:

```python
# return True if text is a valid GUID (xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx), else False
# return True if text is a valid IPv6 address string, else False
```

Optionally create **`src/lab/strings.py`** and try:

```python
# normalize whitespace (collapse spaces/tabs/newlines to single spaces) and lowercase
# count words case-insensitively and return dict[str, int]
```

---

## 3) Turn on “Next Edit Suggestions”
In VS Code:
- **Settings** → search **Next Edit Suggestions** → **Enable**.  
Then make a small change (e.g., add an optional `strict: bool=False` parameter to `parse_date_fr`).  
Observe Copilot proposing follow-up edits across your file(s). Accept the sensible ones.

---

## 4) Write tests with Copilot (pytest)
Create **`tests/test_validators.py`** and seed it lightly:

```python
import pytest
from src.lab.validators import parse_date_fr  # adjust import if your package layout differs

# write tests for parse_date_fr: valid dates, invalid day/month/year, leap years, and non-numeric input
```

Ask Copilot (inline) to **complete** the tests. Then run:

```bash
pytest -q
```

If tests fail, open **Copilot Chat** (workspace scope) and ask:

```
/fix Make the minimal safe changes to code and/or tests so they pass. Show a unified diff only.
```

_Add stretch goals: create tests for your GUID/IPv6 validators, and have Copilot suggest edge cases._

---

## 5) Small refactor with rationale (optional but recommended)
In **Copilot Chat**, with `src/lab/validators.py` open:

```
Refactor validators.py to:
- extract a helper `is_valid_date_ddmmyyyy(text: str) -> bool` reused by parse_date_fr
- add concise docstrings to all public functions
Provide a PR-style diff only, with a 2-sentence rationale.
```

Run `pytest` again.

---

## 6) Add a minimal Python CI (optional, 2 min)
Create **`.github/workflows/python-ci.yml`** and paste:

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

Commit & push to see tests run on PRs.

---

## 7) Wrap-up checkpoint
- [ ] Inline completions accepted (and alternatives cycled)  
- [ ] Functions built from natural-language comments  
- [ ] Next Edit Suggestions enabled & used  
- [ ] `pytest` green for validators (incl. edge cases)  
- [ ] (Optional) CI workflow added and passing on PRs

---

## Troubleshooting
- **No suggestions showing?** Ensure you’re signed into GitHub inside VS Code and both **Copilot** and **Copilot Chat** extensions are enabled.
- **Import path errors in tests?**  
  - Make sure your imports match your actual folder names (`from src.lab.validators import ...`).  
  - If needed, add a blank `__init__.py` under `src/` and `src/lab/`.
- **Windows path issues?** Use `python -m venv .venv` and `.venv\Scripts\activate`.
- **CI can’t find pytest?** The workflow above installs it explicitly; adjust if you keep a `requirements.txt`.
