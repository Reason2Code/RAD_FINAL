"""Address data transfer object for UC #1 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass

from ..domain.entities.customer_enums import AddressType


@dataclass
class AddressDTO:
    street: str
    district: str
    location_type: AddressType = AddressType.HOME
    is_default: bool = False
    delivery_note: str = ""
