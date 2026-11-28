"""Fulfillment enumerations for UC #8 and UC #10 (author: 524H0023)."""
from __future__ import annotations

from enum import Enum


class KitchenStation(str, Enum):
    BROTH = "BROTH"
    GRILL = "GRILL"
    ASSEMBLY = "ASSEMBLY"


class TicketState(str, Enum):
    PENDING = "PENDING"
    IN_PREPARATION = "IN_PREPARATION"
    COOKED = "COOKED"
    ARCHIVED = "ARCHIVED"


class DeliveryStatus(str, Enum):
    PENDING_DISPATCH = "PENDING_DISPATCH"
    ASSIGNED = "ASSIGNED"
    IN_TRANSIT = "IN_TRANSIT"
    DELIVERED = "DELIVERED"
    FAILED_DELIVERY = "FAILED_DELIVERY"
