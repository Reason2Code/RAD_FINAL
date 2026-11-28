"""Brand & menu catalog page integrating UC #14 into SaigonBite Layout (author: 524H0006)."""
from __future__ import annotations

from nicegui import ui

from ...controllers.menu_catalog_controller import MenuCatalogController
from ..catalog_management_view import CatalogManagementView
from ..components.base_page import BasePage
from ..components.layout import Layout


class CatalogPage(BasePage):
    """BasePage wrapper mounting CatalogManagementView inside the shared Layout."""

    def __init__(self, layout: Layout, controller: MenuCatalogController):
        super().__init__(layout)
        self._view = CatalogManagementView(
            controller,
            on_open_brand=lambda brand_id: ui.navigate.to(f"/catalog/{brand_id}"),
        )

    def build(self) -> None:
        self._view.build()
