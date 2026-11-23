"""Cart item data transfer object for UC #3 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class CartItemDTO:
    menu_item_id: str
    brand_id: str
    name: str
    unit_price: float
    quantity: int
