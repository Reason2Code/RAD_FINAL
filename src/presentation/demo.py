#!/usr/bin/env python3
"""Unified SaigonBite demo launcher delegating to NiceGUI app (authors: 524H0003, 524H0023, 524H0006)."""
from __future__ import annotations

from nicegui import ui

import src.presentation.app  # noqa: F401 - registers all unified 6-UC NiceGUI routes


class SaigonBiteDemoLauncher:
    """Starts the unified SaigonBite NiceGUI server on port 8080."""

    def run(self) -> None:
        ui.run(title="SaigonBite", port=8080, host="0.0.0.0", show=False)


if __name__ in {"__main__", "__mp_main__"}:
    SaigonBiteDemoLauncher().run()
