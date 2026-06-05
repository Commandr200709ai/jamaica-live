# AI Projects Workspace

This repository is the home for a modular AI tooling project built to explore simple, expandable workflows.

## What’s here

- `CLAUDE.md` — project roadmap and architectural rules
- `docs/` — documentation and design notes
- `apps/assistant/` — a self-contained AI assistant feature slice with CLI, API, and web frontend
- `libs/` — shared helpers and utilities for workspace modules
- `services/` — placeholder for future service-oriented modules
- `data/` — placeholder for data, fixtures, and datasets
- `scripts/` — helper scripts for running and bootstrapping the workspace
- `pyproject.toml` — Python project metadata and runnable entrypoint
- `.gitignore` — ignores Python artifacts and editor files

## Getting started

1. Open the workspace in VS Code.
2. Create a Python virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   python -m pip install -U pip
   python -m pip install -r requirements.txt
   ```
4. Run the starter app:
   ```powershell
   python -m apps.assistant.main
   ```

## Run the web assistant

1. Start the API server:
   ```powershell
   python -m apps.assistant.api
   ```
2. Open your browser to `http://localhost:8000`.

You can also use the helper script:

```powershell
scripts\run-api.ps1
```

## Useful scripts

- `scripts\setup.ps1` — create the virtual environment and install dependencies
- `scripts\run-app.ps1` — launch the starter assistant app
- `scripts\test.ps1` — run the test suite

## Next steps

- Add a real AI/assistant feature slice
- Build docs for architectural decisions
- Add automated tests and CI configuration
- Expand the `apps/` folder with optional tools and demos
