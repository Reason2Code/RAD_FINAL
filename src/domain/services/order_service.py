"""Order placement orchestration for UC #3 (author: 524H0003)."""
from __future__ import annotations

from decimal import Decimal

from ..entities.cart_item import CartItem
from ..entities.customer_account import CustomerAccount
from ..entities.hub import Hub
from ..entities.money import money
from ..entities.order_aggregate import Order
from ..entities.order_enums import PaymentMethod, PaymentState
from ..entities.payment_transaction import PaymentTransaction
from ..entities.voucher import Voucher
from .checkout_result import CheckoutResult
from .pricing_engine import PricingEngine


class OrderPlacementService:
    """Coordinates hub capacity, pricing, vouchers, payment and persistence."""

    def __init__(self, pricing_engine: PricingEngine, maps_adapter, payment_gateway, repositories):
        self.pricing = pricing_engine
        self.maps = maps_adapter
        self.payment_gateway = payment_gateway
        self.repos = repositories

    def prepare_checkout(
        self,
        customer: CustomerAccount,
        address_id: str,
        cart_items: list[CartItem],
    ) -> CheckoutResult:
        address = next((a for a in customer.active_addresses() if a.address_id == address_id), None)
        if address is None:
            raise ValueError("Delivery address not found")

        hub = self._resolve_hub(cart_items)
        self.pricing.assert_hub_available(hub)
        distance = Decimal(str(self.maps.calculate_distance_km(hub.latitude, hub.longitude, address.latitude, address.longitude)))

        order = Order(customer_id=customer.customer_id, hub_id=hub.hub_id, address=address)
        order.distance_km = money(distance)
        for item in cart_items:
            order.add_item(item)
        order.delivery_fee = self.pricing.delivery_fee(order.distance_km)
        return CheckoutResult(
            order=order,
            payment_methods=self.pricing.payment_methods(order, customer.__class__.__name__ == "ForeignTourist"),
            hub_status="AVAILABLE" if not hub.is_busy() else "BUSY",
        )

    def apply_voucher(self, order: Order, code: str) -> Decimal:
        voucher = self.repos.vouchers.find_by_code(code)
        if voucher is None:
            raise ValueError("Voucher not found")
        discount = self.pricing.apply_voucher(order, voucher)
        voucher.redeem()
        self.repos.vouchers.save(voucher)
        return discount

    def submit_order(self, order: Order, method: PaymentMethod, payment_token: str | None) -> Order:
        if method not in self.pricing.payment_methods(
            order, self.repos.customers.is_tourist(order.customer_id)
        ):
            raise ValueError("Payment method is not eligible for this order")

        transaction = PaymentTransaction(
            order_id=order.order_id,
            method=method,
            amount=order.grand_total(),
        )
        order.attach_payment(transaction)

        if method is PaymentMethod.COD:
            transaction.state = PaymentState.COD_PENDING
        else:
            result = self.payment_gateway.authorize(method.value, transaction.amount, payment_token)
            transaction.state = (
                PaymentState.AUTHORIZED if result["success"] else PaymentState.FAILED
            )
            transaction.gateway_reference = result.get("reference")

        if transaction.state is PaymentState.FAILED:
            self.repos.orders.save(order)
            raise ValueError("Payment declined; order preserved for retry")

        hub = self.repos.hubs.find_by_id(order.hub_id)
        hub.reserve_capacity()
        order.mark_placed()
        if order.address is not None:
            self.repos.customers.mark_active_order_address(order.address.address_id)
        self.repos.orders.save(order)
        self.repos.hubs.save(hub)
        return order

    def _resolve_hub(self, cart_items: list[CartItem]) -> Hub:
        if not cart_items:
            raise ValueError("Cart is empty")
        hub_ids = {self.repos.menu_items.hub_id_for(item.menu_item_id) for item in cart_items}
        if len(hub_ids) != 1:
            raise ValueError("All cart items must belong to the same hub")
        hub = self.repos.hubs.find_by_id(hub_ids.pop())
        if hub is None:
            raise ValueError("Hub not found")
        return hub
