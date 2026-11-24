"""Delivery address entity for UC #1 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4

from .customer_enums import AddressType


@dataclass
class CustomerAddress:
    """Delivery address owned by a customer; deletion is a soft archive."""

    street: str
    district: str
    location_type: AddressType = AddressType.HOME
    city: str = "Ho Chi Minh City"
    latitude: float | None = None
    longitude: float | None = None
    delivery_note: str = ""
    address_id: str = field(default_factory=lambda: str(uuid4()))
    is_default: bool = False
    is_archived: bool = False
    archived_at: datetime | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def archive(self) -> None:
        self.is_archived = True
        self.is_default = False
        self.archived_at = datetime.now(timezone.utc)

    def is_hotel_location(self) -> bool:
        return self.location_type is AddressType.HOTEL
