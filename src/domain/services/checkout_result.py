"""Checkout result value object for UC #3 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass

from ..entities.order_aggregate import Order
from ..entities.order_enums import PaymentMethod


@dataclass
class CheckoutResult:
    order: Order
    payment_methods: list[PaymentMethod]
    hub_status: str
