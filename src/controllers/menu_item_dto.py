"""Menu item data transfer object for UC #14 (author: 524H0006)."""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from ..domain.entities.catalog_enums import MenuItemState, StationType


@dataclass
class MenuItemDTO:
    item_name: str
    brand_id: str
    station_type: StationType | str
    item_base_price: Decimal | int | str
    item_description: str = ""
    item_state: MenuItemState = MenuItemState.AVAILABLE
    item_id: str | None = None