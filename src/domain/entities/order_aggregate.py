"""Order aggregate entity for UC #3 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from uuid import uuid4

from .cart_item import CartItem
from .customer_address import CustomerAddress
from .money import COD_LIMIT_VND, DELIVERY_BASE_VND, DELIVERY_PER_KM_VND, money
from .order_enums import OrderState, PaymentMethod, PaymentState
from .order_item import OrderItem
from .payment_transaction import PaymentTransaction
from .voucher import Voucher


@dataclass
class Order:
    """Order aggregate with locked financials after successful placement."""

    customer_id: str
    hub_id: str
    address: CustomerAddress | None
    items: list[OrderItem] = field(default_factory=list)
    state: OrderState = OrderState.BUILDING_CART
    distance_km: Decimal = money(0)
    food_subtotal: Decimal = money(0)
    delivery_fee: Decimal = money(0)
    voucher_discount: Decimal = money(0)
    voucher_code: str | None = None
    payment: PaymentTransaction | None = None
    order_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def add_item(self, item: CartItem) -> None:
        if not item.available:
            raise ValueError(f"Menu item {item.menu_item_id} is out of stock")
        if item.quantity <= 0:
            raise ValueError("Quantity must be positive")
        self.items.append(
            OrderItem(
                menu_item_id=item.menu_item_id,
                brand_id=item.brand_id,
                name=item.name,
                quantity=item.quantity,
                unit_price=money(item.unit_price),
            )
        )
        self.recalculate_totals()

    def brand_ids(self) -> set[str]:
        return {item.brand_id for item in self.items}

    def recalculate_totals(self) -> None:
        self.food_subtotal = money(sum((item.line_total() for item in self.items), money(0)))
        self.delivery_fee = money(
            DELIVERY_BASE_VND + DELIVERY_PER_KM_VND * self.distance_km
        )
        self.state = OrderState.PRICED

    def apply_voucher(self, voucher: Voucher) -> Decimal:
        if not voucher.is_valid_for(self.food_subtotal, self.brand_ids()):
            raise ValueError("Voucher is invalid for this order")
        self.voucher_discount = voucher.discount_for(self.food_subtotal)
        self.voucher_code = voucher.code
        self.recalculate_totals()
        self.voucher_discount = voucher.discount_for(self.food_subtotal)
        return self.voucher_discount

    def grand_total(self) -> Decimal:
        return money(self.food_subtotal + self.delivery_fee - self.voucher_discount)

    def payment_options(self, is_tourist: bool) -> list[PaymentMethod]:
        options: list[PaymentMethod] = []
        if self.grand_total() <= COD_LIMIT_VND and not (
            self.address and self.address.is_hotel_location()
        ):
            options.append(PaymentMethod.COD)
        options.append(
            PaymentMethod.INTERNATIONAL_GATEWAY if is_tourist else PaymentMethod.DOMESTIC_GATEWAY
        )
        return options

    def attach_payment(self, transaction: PaymentTransaction) -> None:
        self.payment = transaction
        self.state = OrderState.AWAITING_PAYMENT

    def mark_placed(self) -> None:
        if self.state is not OrderState.AWAITING_PAYMENT or self.payment is None:
            raise ValueError("Payment must be attached before placing the order")
        if self.payment.state not in (PaymentState.AUTHORIZED, PaymentState.COD_PENDING):
            raise ValueError("Payment is not authorized")
        self.state = OrderState.PLACED

    def cancel(self) -> None:
        if self.state is not OrderState.PLACED:
            raise ValueError("Only PLACED orders can be cancelled")
        self.state = OrderState.CANCELLED

    # Fulfillment lifecycle transitions (UC #8 & UC #10, author: 524H0023)
    def confirm(self) -> None:
        if self.state is not OrderState.PLACED:
            raise ValueError("Only PLACED orders can be confirmed for kitchen prep")
        self.state = OrderState.CONFIRMED

    def start_preparing(self) -> None:
        if self.state not in (OrderState.PLACED, OrderState.CONFIRMED):
            raise ValueError("Order must be PLACED or CONFIRMED to start preparing")
        self.state = OrderState.PREPARING

    def mark_ready_for_pickup(self) -> None:
        if self.state is not OrderState.PREPARING:
            raise ValueError("Order must be PREPARING before marking READY_FOR_PICKUP")
        self.state = OrderState.READY_FOR_PICKUP

    def mark_in_transit(self) -> None:
        if self.state is not OrderState.READY_FOR_PICKUP:
            raise ValueError("Order must be READY_FOR_PICKUP before shipper pickup")
        self.state = OrderState.IN_TRANSIT

    def mark_delivered(self) -> None:
        if self.state is not OrderState.IN_TRANSIT:
            raise ValueError("Order must be IN_TRANSIT before delivery confirmation")
        self.state = OrderState.DELIVERED
        if self.payment and self.payment.method is PaymentMethod.COD:
            self.payment.state = PaymentState.COD_COLLECTED

    def mark_failed_delivery(self) -> None:
        if self.state is not OrderState.IN_TRANSIT:
            raise ValueError("Order must be IN_TRANSIT to mark FAILED_DELIVERY")
        self.state = OrderState.FAILED_DELIVERY
