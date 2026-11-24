"""Customer-related enumerations for UC #1 (author: 524H0003)."""
from __future__ import annotations

from enum import Enum


class AccountState(str, Enum):
    PENDING_OTP = "PENDING_OTP"
    ACTIVE = "ACTIVE"
    SUSPENDED = "SUSPENDED"
    DEACTIVATED = "DEACTIVATED"


class AddressType(str, Enum):
    HOME = "HOME"
    OFFICE = "OFFICE"
    HOTEL = "HOTEL"
