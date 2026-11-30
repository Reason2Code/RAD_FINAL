"""Menu item entity for UC #14 (author: 524H0006)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from uuid import uuid4

from .catalog_enums import MenuItemState, StationType
from .money import money


@dataclass
class MenuItem:
    item_name: str
    item_description: str
    brand_id: str
    station_type: StationType
    item_base_price: Decimal = money(1000)
    is_available: bool = True
    item_id: str = field(default_factory=lambda: str(uuid4()))
    item_state: MenuItemState = MenuItemState.AVAILABLE
    is_archived: bool = False
    archived_at: datetime | None = None
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        self.item_base_price = money(self.item_base_price)
        if self.item_base_price <= 0:
            raise ValueError("Item base price must be greater than 0.")
        self.item_name = self.item_name.strip()
        if not self.item_name:
            raise ValueError("Item name cannot be empty.")

    def update_details(
        self,
        item_name: str | None = None,
        item_description: str | None = None,
        station_type: StationType | None = None,
        item_base_price: Decimal | None = None,
    ) -> None:
        if self.is_archived:
            raise ValueError("Cannot update an archived menu item.")
        if item_name is not None:
            if not item_name.strip():
                raise ValueError("Item name cannot be empty.")
            self.item_name = item_name.strip()
        if item_description is not None:
            if not item_description.strip():
                raise ValueError("Item description cannot be empty.")
            self.item_description = item_description.strip()
        if station_type is not None:
            self.station_type = station_type
        if item_base_price is not None:
            normalized = money(item_base_price)
            if normalized <= 0:
                raise ValueError("Item base price must be greater than 0.")
            self.item_base_price = normalized

        self.updated_at = datetime.now(timezone.utc)

    def toggle_availability(self, is_out_of_stock: bool) -> None:
        if self.is_archived:
            raise ValueError("Cannot toggle availability of an archived menu item.")
        self.item_state = MenuItemState.OUT_OF_STOCK if is_out_of_stock else MenuItemState.AVAILABLE
        self.is_available = not is_out_of_stock
        self.updated_at = datetime.now(timezone.utc)

    def deactivate(self) -> None:
        self.is_archived = True
        self.is_available = False
        self.item_state = MenuItemState.ARCHIVED
        self.archived_at = datetime.now(timezone.utc)
        self.updated_at = datetime.now(timezone.utc)

    def activate(self) -> None:
        self.is_archived = False
        self.archived_at = None
        self.item_state = MenuItemState.AVAILABLE
        self.is_available = True
        self.updated_at = datetime.now(timezone.utc)