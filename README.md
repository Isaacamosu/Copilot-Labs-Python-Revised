# GitHub Copilot Demo (Python lab)

This repository is a Python port of the `gh-copilot-demo` learning lab. It contains a small Flask-based Album API and a minimal static viewer.

Contents
- `album_api/` - Flask API (runs on port 3000)
- `album_viewer/` - Static HTML viewer (open in browser)
- `tests/` - Pytest tests
- `requirements.txt` - Python dependencies

Quick start (Windows PowerShell)

1. Create and activate a virtual environment:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Start the API:

```powershell
python -m album_api.app
```

3. Open `album_viewer/index.html` in your browser. The viewer will call the API at `http://localhost:3000`.

4. Run tests:

```powershell
pytest -q
```

Notes
- This is intentionally small and in-memory — good for demoing Copilot-guided development exercises.
- Next steps: add authentication, persistence, or a richer frontend (React/Vue) as exercises.
