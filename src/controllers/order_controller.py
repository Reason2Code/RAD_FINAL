"""Order placement controller (UC #3, author 524H0003)."""
from __future__ import annotations

from ..domain.entities.cart_item import CartItem
from ..domain.entities.customer_account import CustomerAccount
from ..domain.entities.customer_address import CustomerAddress
from ..domain.entities.order_aggregate import Order
from ..domain.entities.order_enums import PaymentMethod
from ..domain.services.checkout_result import CheckoutResult
from ..domain.services.order_service import OrderPlacementService
from .cart_item_dto import CartItemDTO
from .checkout_dto import CheckoutDTO


class OrderPlacementController:
    """Use-case façade for UC #3: Place an Order."""

    def __init__(self, service: OrderPlacementService):
        self.service = service

    def prepare_checkout(
        self,
        customer: CustomerAccount,
        address_id: str,
        cart_items: list[CartItemDTO],
    ) -> CheckoutDTO:
        domain_items = [
            CartItem(
                menu_item_id=item.menu_item_id,
                brand_id=item.brand_id,
                name=item.name,
                unit_price=item.unit_price,
                quantity=item.quantity,
            )
            for item in cart_items
        ]
        result: CheckoutResult = self.service.prepare_checkout(customer, address_id, domain_items)
        return CheckoutDTO(
            order=result.order,
            payment_methods=result.payment_methods,
            hub_status=result.hub_status,
        )

    def list_delivery_addresses(self, customer_id: str) -> list[CustomerAddress]:
        customer = self.service.repos.customers.find_by_id(customer_id)
        return customer.active_addresses() if customer else []

    def apply_voucher(self, order: Order, code: str) -> float:
        discount = self.service.apply_voucher(order, code)
        return float(discount)

    def submit_order(
        self, order: Order, method: PaymentMethod, payment_token: str | None
    ) -> Order:
        return self.service.submit_order(order, method, payment_token)