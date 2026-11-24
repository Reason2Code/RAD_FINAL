"""Cart item entity for UC #3 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from .money import money


@dataclass
class CartItem:
    menu_item_id: str
    brand_id: str
    name: str
    unit_price: Decimal
    quantity: int
    available: bool = True

    def line_total(self) -> Decimal:
        return money(self.unit_price * self.quantity)
