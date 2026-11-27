"""Kitchen KDS page integrating UC #8 into SaigonBite Layout (author: 524H0023)."""
from __future__ import annotations

from typing import Callable

from ..components.base_page import BasePage
from ..components.layout import Layout
from ...controllers.kitchen_controller import KitchenOrderController
from ..kitchen_view import KitchenDisplayView


class KitchenPage(BasePage):
    """BasePage wrapper mounting KitchenDisplayView inside the shared Layout."""

    def __init__(
        self,
        layout: Layout,
        controller: KitchenOrderController,
        hub_id: str = "HUB-001",
        on_order_ready: Callable[[str], None] | None = None,
    ):
        super().__init__(layout)
        self._view = KitchenDisplayView(controller, hub_id=hub_id, on_order_ready=on_order_ready)

    def build(self) -> None:
        self._view.build()
