# AI Assistant Feature Slice

This folder contains the small AI assistant feature slice for the workspace.

It is intentionally self-contained under `apps/assistant/` and includes:

- `main.py` — CLI entrypoint with menu and chat mode
- `behavior.py` — assistant response logic and small behavior library
- `api.py` — simple local HTTP API server
- `static/` — web chat frontend assets
- `__init__.py` — package export for `Assistant`

Use this folder as the isolated implementation area for the assistant behavior, web API, and frontend.
