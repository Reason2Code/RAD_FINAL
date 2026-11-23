"""Pricing, voucher and payment eligibility rules for UC #3 (author: 524H0003)."""
from __future__ import annotations

from decimal import Decimal

from ..entities.hub import Hub
from ..entities.money import COD_LIMIT_VND, DELIVERY_BASE_VND, DELIVERY_PER_KM_VND, money
from ..entities.order_aggregate import Order
from ..entities.order_enums import PaymentMethod
from ..entities.voucher import Voucher


class PricingEngine:
    """Information expert for order financial calculations."""

    def delivery_fee(self, distance_km: Decimal, absorbed_surcharge: Decimal = money(0)) -> Decimal:
        if distance_km < 0:
            raise ValueError("Distance cannot be negative")
        return money(DELIVERY_BASE_VND + DELIVERY_PER_KM_VND * distance_km - absorbed_surcharge)

    def apply_voucher(self, order: Order, voucher: Voucher) -> Decimal:
        return order.apply_voucher(voucher)

    def payment_methods(self, order: Order, is_tourist: bool) -> list[PaymentMethod]:
        methods: list[PaymentMethod] = []
        if order.grand_total() <= COD_LIMIT_VND and not (
            order.address and order.address.is_hotel_location()
        ):
            methods.append(PaymentMethod.COD)
        methods.append(
            PaymentMethod.INTERNATIONAL_GATEWAY if is_tourist else PaymentMethod.DOMESTIC_GATEWAY
        )
        return methods

    def assert_hub_available(self, hub: Hub) -> None:
        if hub.is_busy():
            raise ValueError("Hub is BUSY: reroute or accept the +20 minute delay")
