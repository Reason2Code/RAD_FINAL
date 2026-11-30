"""Order line item entity for UC #3 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from uuid import uuid4

from .money import money


@dataclass
class OrderItem:
    menu_item_id: str
    brand_id: str
    name: str
    quantity: int
    unit_price: Decimal
    order_item_id: str = field(default_factory=lambda: str(uuid4()))

    def line_total(self) -> Decimal:
        return money(self.unit_price * self.quantity)
