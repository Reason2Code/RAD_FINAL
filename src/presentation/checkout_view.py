"""Checkout CLI view for UC #3 (author: 524H0003)."""
from __future__ import annotations

from ..controllers.cart_item_dto import CartItemDTO
from ..controllers.checkout_dto import CheckoutDTO
from ..controllers.order_controller import OrderPlacementController
from ..domain.entities.customer_account import CustomerAccount
from ..domain.entities.order_aggregate import Order
from ..domain.entities.order_enums import PaymentMethod


class CheckoutView:
    """Boundary for UC #3: place an order."""

    def __init__(self, controller: OrderPlacementController):
        self.controller = controller

    def run_checkout(self, customer: CustomerAccount) -> Order | None:
        print("\n=== Place an Order ===")
        addresses = self.controller.list_delivery_addresses(customer.customer_id)
        if not addresses:
            print("No delivery address found. Add one first.")
            return None

        print("Select delivery address:")
        for i, addr in enumerate(addresses, 1):
            default = " (default)" if addr.is_default else ""
            print(f"  {i}. {addr.street}, {addr.district} [{addr.location_type.value}]{default}")
        idx = int(input("Choice: ")) - 1
        address = addresses[idx]

        cart = [
            CartItemDTO("MI-001", "BR-001", "Phở Bò", 65000, 2),
            CartItemDTO("MI-002", "BR-001", "Bánh Mì Thịt", 45000, 1),
        ]
        print("\nCart:")
        for item in cart:
            print(f"  {item.quantity}x {item.name} @ {item.unit_price:,.0f} VND")

        checkout: CheckoutDTO = self.controller.prepare_checkout(customer, address.address_id, cart)
        print(f"\nHub status: {checkout.hub_status}")
        print(f"Distance: {checkout.order.distance_km:.1f} km")
        print(f"Food subtotal: {checkout.order.food_subtotal:,.0f} VND")
        print(f"Delivery fee: {checkout.order.delivery_fee:,.0f} VND")
        print(f"Grand total: {checkout.order.grand_total():,.0f} VND")

        if input("\nApply voucher? [y/N]: ").lower() == "y":
            code = input("Voucher code: ").strip()
            try:
                discount = self.controller.apply_voucher(checkout.order, code)
                print(f"Discount applied: {discount:,.0f} VND")
                print(f"New total: {checkout.order.grand_total():,.0f} VND")
            except ValueError as e:
                print(f"Voucher error: {e}")

        print("\nAvailable payment methods:")
        for i, m in enumerate(checkout.payment_methods, 1):
            print(f"  {i}. {m.value}")
        pay_idx = int(input("Select: ")) - 1
        method = checkout.payment_methods[pay_idx]

        token = None
        if method != PaymentMethod.COD:
            token = input("Payment token (demo): ").strip()

        try:
            order = self.controller.submit_order(checkout.order, method, token)
            print(f"\n✅ Order placed! ID: {order.order_id}")
            print(f"Status: {order.state.value}")
            if method == PaymentMethod.COD:
                print("COD pending — shipper will collect cash on delivery.")
            return order
        except ValueError as e:
            print(f"\n❌ Order failed: {e}")
            return None
