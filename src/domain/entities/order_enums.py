"""Order-related enumerations for UC #3 (author: 524H0003)."""
from __future__ import annotations

from enum import Enum


class OrderState(str, Enum):
    BUILDING_CART = "BUILDING_CART"
    PRICED = "PRICED"
    AWAITING_PAYMENT = "AWAITING_PAYMENT"
    PLACED = "PLACED"
    CANCELLED = "CANCELLED"


class PaymentMethod(str, Enum):
    COD = "COD"
    DOMESTIC_GATEWAY = "DOMESTIC_GATEWAY"
    INTERNATIONAL_GATEWAY = "INTERNATIONAL_GATEWAY"


class PaymentState(str, Enum):
    PENDING = "PENDING"
    AUTHORIZED = "AUTHORIZED"
    FAILED = "FAILED"
    COD_PENDING = "COD_PENDING"
    COD_COLLECTED = "COD_COLLECTED"
