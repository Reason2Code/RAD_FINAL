"""Virtual Brand Detail page integrating UC #14 menu management into SaigonBite Layout (author: 524H0006)."""
from __future__ import annotations

from nicegui import ui

from ...controllers.menu_catalog_controller import MenuCatalogController
from ..brand_detail_view import BrandDetailView
from ..components.base_page import BasePage
from ..components.layout import Layout


class BrandDetailPage(BasePage):
    """BasePage wrapper mounting BrandDetailView inside the shared Layout."""

    def __init__(self, layout: Layout, controller: MenuCatalogController, brand_id: str):
        super().__init__(layout)
        self._view = BrandDetailView(
            controller,
            brand_id=brand_id,
            on_back=lambda: ui.navigate.to("/catalog"),
        )

    def build(self) -> None:
        self._view.build()
