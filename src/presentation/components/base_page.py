"""Base page class for all SaigonBite pages (author: 524H0003)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from nicegui import ui
from typing import Optional


class BasePage(ABC):
    """Abstract base class for all pages."""

    def __init__(self, layout: 'Layout'):
        self.layout = layout
        self._container: Optional[ui.element] = None

    @abstractmethod
    def build(self) -> None:
        """Build the page content. Must be implemented by subclasses."""
        pass

    def show(self) -> None:
        """Show this page in the layout."""
        self.layout.set_content(self.build)

    def notify(self, message: str, type: str = 'info') -> None:
        """Show a notification."""
        ui.notify(message, type=type)

    def show_error(self, message: str) -> None:
        """Show an error notification."""
        self.notify(message, type='negative')

    def show_success(self, message: str) -> None:
        """Show a success notification."""
        self.notify(message, type='positive')

    def show_warning(self, message: str) -> None:
        """Show a warning notification."""
        self.notify(message, type='warning')

    def show_info(self, message: str) -> None:
        """Show an info notification."""
        self.notify(message, type='info')