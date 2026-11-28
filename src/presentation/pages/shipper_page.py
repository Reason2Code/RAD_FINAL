"""Shipper delivery page integrating UC #10 into SaigonBite Layout (author: 524H0023)."""
from __future__ import annotations

from ..components.base_page import BasePage
from ..components.layout import Layout
from ...controllers.delivery_controller import ShipperDeliveryController
from ..delivery_view import ShipperDeliveryView


class ShipperPage(BasePage):
    """BasePage wrapper mounting ShipperDeliveryView inside the shared Layout."""

    def __init__(
        self,
        layout: Layout,
        controller: ShipperDeliveryController,
        shipper_id: str = "SHP-001",
    ):
        super().__init__(layout)
        self._view = ShipperDeliveryView(controller, shipper_id=shipper_id)

    def build(self) -> None:
        self._view.build()
