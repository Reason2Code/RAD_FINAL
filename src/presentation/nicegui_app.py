"""Thin shim — delegates to the unified SaigonBite app (src.presentation.app)."""
from __future__ import annotations

import src.presentation.app  # noqa: F401 - registers all unified 6-UC NiceGUI routes
from nicegui import ui

if __name__ in {"__main__", "__mp_main__"}:
    ui.run(title="SaigonBite", port=8093, host="127.0.0.1", show=False,
           storage_secret="saigonbite-rbac-session-secret")
