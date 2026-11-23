"""Checkout data transfer object for UC #3 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass

from ..domain.entities.order_aggregate import Order
from ..domain.entities.order_enums import PaymentMethod


@dataclass
class CheckoutDTO:
    order: Order
    payment_methods: list[PaymentMethod]
    hub_status: str
