"""Checkout NiceGUI view for UC #3 (author: 524H0003)."""
from __future__ import annotations

from nicegui import ui

from ..controllers.cart_item_dto import CartItemDTO
from ..controllers.checkout_dto import CheckoutDTO
from ..controllers.order_controller import OrderPlacementController
from ..domain.entities.customer_account import CustomerAccount
from ..domain.entities.order_aggregate import Order
from ..domain.entities.order_enums import PaymentMethod


class CheckoutView:
    """Boundary for UC #3: place an order (NiceGUI)."""

    def __init__(self, controller: OrderPlacementController):
        self.controller = controller
        self._customer: CustomerAccount | None = None
        self._checkout: CheckoutDTO | None = None
        self._selected_address_id: str | None = None
        self._cart: list[CartItemDTO] = []
        self._payment_radio = None

    def build(self, customer: CustomerAccount) -> None:
        """Build the checkout UI for a given customer."""
        self._customer = customer
        self._load_cart()

        with ui.column().classes('w-full max-w-3xl mx-auto p-4 gap-4'):
            ui.label('Place an Order').classes('text-h4 text-center')

            # Address selection
            with ui.card().classes('w-full p-4') as self._address_card:
                ui.label('Select Delivery Address').classes('text-h6 mb-2')
                addresses = self.controller.list_delivery_addresses(customer.customer_id)
                if not addresses:
                    ui.label('No delivery address found. Add one first.').classes('text-negative')
                    return

                self._address_radio = ui.radio(
                    options={addr.address_id: f'{addr.street}, {addr.district} [{addr.location_type.value}]' + (' ★ DEFAULT' if addr.is_default else '') for addr in addresses},
                    value=addresses[0].address_id,
                ).classes('w-full')
                self._selected_address_id = addresses[0].address_id
                self._address_radio.on('update:model-value', lambda e: setattr(self, '_selected_address_id', e.value))

                ui.button('Continue to Pricing', on_click=self._handle_prepare_checkout).classes('w-full mt-4 bg-primary text-white')

            # Pricing summary (initially hidden)
            with ui.card().classes('w-full p-4') as self._pricing_card:
                self._pricing_card.visible = False
                ui.label('Pricing Summary').classes('text-h6 mb-2')
                self._pricing_container = ui.column().classes('w-full gap-2')

                with ui.row().classes('w-full justify-end gap-2 mt-4'):
                    self._voucher_input = ui.input('Voucher code').classes('w-48')
                    ui.button('Apply', on_click=self._handle_apply_voucher).classes('bg-secondary text-white')

                ui.button('Continue to Payment', on_click=self._show_payment).classes('w-full mt-4 bg-primary text-white')

            # Payment selection (initially hidden)
            with ui.card().classes('w-full p-4') as self._payment_card:
                self._payment_card.visible = False
                ui.label('Select Payment Method').classes('text-h6 mb-2')
                # Payment radio will be created in _show_payment when we have the options
                self._payment_radio_container = ui.column().classes('w-full')

                self._token_input = ui.input('Payment token (for online payment)').classes('w-full mt-2')
                self._token_input.visible = False

                ui.button('Place Order', on_click=self._handle_submit_order).classes('w-full mt-4 bg-positive text-white')

            # Order confirmation (initially hidden)
            with ui.card().classes('w-full p-4') as self._confirmation_card:
                self._confirmation_card.visible = False
                self._confirmation_container = ui.column().classes('w-full gap-2')

    def _load_cart(self) -> None:
        """Load demo cart items."""
        self._cart = [
            CartItemDTO("MI-001", "BR-001", "Phở Bò", 65000, 2),
            CartItemDTO("MI-002", "BR-001", "Bánh Mì Thịt", 45000, 1),
        ]

    def _handle_prepare_checkout(self) -> None:
        """Prepare checkout and show pricing."""
        if not self._selected_address_id:
            ui.notify('Please select a delivery address', type='negative')
            return

        try:
            self._checkout = self.controller.prepare_checkout(self._customer, self._selected_address_id, self._cart)
            self._show_pricing()
            self._address_card.visible = False
            self._pricing_card.visible = True
        except ValueError as e:
            ui.notify(str(e), type='negative')

    def _show_pricing(self) -> None:
        """Display pricing breakdown."""
        self._pricing_container.clear()
        with self._pricing_container:
            order = self._checkout.order
            ui.label(f'Hub status: {self._checkout.hub_status}').classes('text-body1')
            ui.label(f'Distance: {order.distance_km:.1f} km').classes('text-body1')
            ui.label(f'Food subtotal: {order.food_subtotal:,.0f} VND').classes('text-body1')
            ui.label(f'Delivery fee: {order.delivery_fee:,.0f} VND').classes('text-body1')

            if order.voucher_discount > 0:
                ui.label(f'Voucher discount: -{order.voucher_discount:,.0f} VND').classes('text-body1 text-positive')

            ui.label(f'Grand total: {order.grand_total():,.0f} VND').classes('text-h6 text-primary')

            # Store payment methods for later
            self._payment_methods = self._checkout.payment_methods

    def _handle_apply_voucher(self) -> None:
        """Apply voucher code."""
        code = self._voucher_input.value.strip()
        if not code:
            ui.notify('Enter a voucher code', type='negative')
            return

        try:
            discount = self.controller.apply_voucher(self._checkout.order, code)
            ui.notify(f'Discount applied: {discount:,.0f} VND', type='positive')
            self._show_pricing()
        except ValueError as e:
            ui.notify(str(e), type='negative')

    def _show_payment(self) -> None:
        """Show payment selection."""
        self._pricing_card.visible = False
        self._payment_card.visible = True

        # Create payment radio with actual options
        self._payment_radio_container.clear()
        with self._payment_radio_container:
            self._payment_radio = ui.radio(
                options={m.value: m.value for m in self._payment_methods},
                value=self._payment_methods[0].value,
            ).classes('w-full')
            self._payment_radio.on('update:model-value', self._on_payment_change)

    def _on_payment_change(self, e) -> None:
        """Handle payment method change."""
        method = PaymentMethod(e.value)
        self._token_input.visible = method != PaymentMethod.COD

    def _handle_submit_order(self) -> None:
        """Submit the order."""
        if self._payment_radio is None:
            ui.notify('Please select a payment method', type='negative')
            return

        method = PaymentMethod(self._payment_radio.value)
        token = self._token_input.value.strip() if method != PaymentMethod.COD else None

        try:
            order = self.controller.submit_order(self._checkout.order, method, token)
            self._show_confirmation(order)
            self._payment_card.visible = False
            self._confirmation_card.visible = True
        except ValueError as e:
            ui.notify(str(e), type='negative')

    def _show_confirmation(self, order: Order) -> None:
        """Display order confirmation."""
        self._confirmation_container.clear()
        with self._confirmation_container:
            ui.label('✅ Order Placed Successfully!').classes('text-h5 text-positive text-center')
            ui.label(f'Order ID: {order.order_id}').classes('text-h6 text-center')
            ui.label(f'Status: {order.state.value}').classes('text-body1 text-center')
            ui.label(f'Total: {order.grand_total():,.0f} VND').classes('text-body1 text-center')

            if order.payment_method == PaymentMethod.COD:
                ui.label('COD pending — shipper will collect cash on delivery.').classes('text-body1 text-center text-warning')
            else:
                ui.label('Payment authorized.').classes('text-body1 text-center text-positive')

            ui.label('Kitchen KDS has received prep tickets (UC #8).').classes('text-body1 text-center')
            ui.label('Shipper dispatch triggered (UC #10).').classes('text-body1 text-center')
