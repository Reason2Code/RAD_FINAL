"""Checkout page for UC #3 using new component architecture (author: 524H0003)."""
from __future__ import annotations

from nicegui import ui
from typing import Optional
from decimal import Decimal

from ..components.base_page import BasePage
from ..components.layout import Layout
from ..components.ui_components import Card, Form, FormField, Alert, LoadingSpinner, Stepper, DataTable
from src.controllers.order_controller import OrderPlacementController
from src.controllers.cart_item_dto import CartItemDTO
from src.controllers.checkout_dto import CheckoutDTO
from src.domain.entities.customer_account import CustomerAccount
from src.domain.entities.order_aggregate import Order
from src.domain.entities.order_enums import PaymentMethod


class CheckoutPage(BasePage):
    """Checkout page with stepper-based flow."""

    def __init__(
        self,
        layout: Layout,
        controller: OrderPlacementController,
        customer: CustomerAccount,
        cart_items: Optional[list[CartItemDTO]] = None,
        on_order_placed: Optional[callable] = None,
    ):
        super().__init__(layout)
        self._initial_cart = cart_items
        self._on_order_placed = on_order_placed
        self.controller = controller
        self._customer = customer
        self._checkout: Optional[CheckoutDTO] = None
        self._selected_address_id: Optional[str] = None
        self._cart: list[CartItemDTO] = []
        self._payment_methods: list[PaymentMethod] = []
        self._selected_payment_method: Optional[PaymentMethod] = None
        self._spinner = LoadingSpinner()
        self._stepper: Optional[Stepper] = None

    def build(self) -> None:
        """Build the checkout page."""
        # Load cart
        self._load_cart()

        with ui.column().classes('w-full max-w-3xl mx-auto gap-6'):
            # Header with order summary
            with Card('Place an Order', f'Customer: {self._customer.full_name}'):
                self._build_order_summary()

            # Stepper for checkout flow
            self._stepper = Stepper(
                steps=['Delivery Address', 'Pricing', 'Payment', 'Confirmation'],
                classes='w-full'
            )
            with self._stepper:
                # Step 1: Address Selection
                with self._stepper.get_panel(0):
                    self._build_address_step()

                # Step 2: Pricing
                with self._stepper.get_panel(1):
                    self._build_pricing_step()

                # Step 3: Payment
                with self._stepper.get_panel(2):
                    self._build_payment_step()

                # Step 4: Confirmation
                with self._stepper.get_panel(3):
                    self._build_confirmation_step()

            # Navigation buttons
            with ui.row().classes('w-full justify-between mt-4'):
                self._back_btn = ui.button('Back', on_click=self._go_back).props('flat').classes('text-gray-600')
                self._next_btn = ui.button('Next', on_click=self._go_next).classes('bg-primary text-white')
                self._place_order_btn = ui.button('Place Order', on_click=self._place_order).classes('bg-positive text-white')
                self._place_order_btn.visible = False

    def _load_cart(self) -> None:
        """Load the cart built on /menu; fall back to demo items when none is supplied."""
        if self._initial_cart:
            self._cart = list(self._initial_cart)
            return
        self._cart = [
            CartItemDTO("MI-001", "BR-001", "Phở Bò", 65000, 2),
            CartItemDTO("MI-002", "BR-001", "Bánh Mì Thịt", 45000, 1),
        ]

    def _build_order_summary(self) -> None:
        """Build order summary at top."""
        with ui.row().classes('w-full gap-4 items-center'):
            ui.label(f'{len(self._cart)} items').classes('text-h6 text-primary')
            food_subtotal = sum(item.unit_price * item.quantity for item in self._cart)
            ui.label(f'Food: {food_subtotal:,.0f} VND').classes('text-body1 text-gray-600')
            ui.space()
            ui.button('Edit Cart', on_click=self._edit_cart).props('flat').classes('text-primary')

    def _build_address_step(self) -> None:
        """Build address selection step."""
        with Card('Select Delivery Address', 'Choose where to deliver your order'):
            addresses = self.controller.list_delivery_addresses(self._customer.customer_id)
            if not addresses:
                Alert.warning('No delivery addresses found. Please add an address first.')
                ui.button('Go to Address Management', on_click=lambda: ui.navigate.to('/addresses')).classes('mt-4 bg-primary text-white')
                return

            # Radio group for address selection
            self._address_radio = ui.radio(
                options={
                    addr.address_id: f'{addr.street}, {addr.district} [{addr.location_type.value}]' + (' ★ DEFAULT' if addr.is_default else '')
                    for addr in addresses
                },
                value=addresses[0].address_id
            ).classes('w-full')
            self._address_radio.on('update:model-value', lambda e: setattr(self, '_selected_address_id', e.value))
            self._selected_address_id = addresses[0].address_id

            # Address preview
            with ui.column().classes('w-full gap-2 mt-4'):
                for addr in addresses:
                    with ui.row().classes('w-full items-center p-3 bg-gray-50 rounded-lg gap-3'):
                        ui.icon('location_on').classes('text-primary')
                        with ui.column():
                            ui.label(f'{addr.street}, {addr.district}').classes('font-medium')
                            ui.label(f'{addr.location_type.value} • {"Default" if addr.is_default else ""}').classes('text-sm text-gray-500')
                        if addr.is_default:
                            ui.badge('DEFAULT', color='primary')

    def _build_pricing_step(self) -> None:
        """Build pricing step."""
        with Card('Pricing Summary', 'Review your order details'):
            self._pricing_container = ui.column().classes('w-full gap-3')
            
            # Voucher section
            with ui.row().classes('w-full gap-2'):
                self._voucher_input = ui.input('Voucher Code', placeholder='Enter voucher code').classes('flex-1')
                ui.button('Apply', on_click=self._apply_voucher).classes('bg-secondary text-white')

    def _build_payment_step(self) -> None:
        """Build payment selection step."""
        with Card('Select Payment Method', 'Choose how to pay for your order'):
            self._payment_radio_container = ui.column().classes('w-full gap-3')
            
            # Payment token input (for online payments)
            self._token_input = ui.input('Payment Token', placeholder='Enter payment token for online payment').classes('w-full')
            self._token_input.visible = False

    def _build_confirmation_step(self) -> None:
        """Build confirmation step."""
        with Card('Order Confirmation', 'Your order has been placed successfully'):
            self._confirmation_container = ui.column().classes('w-full gap-3 text-center')
            ui.icon('check_circle').classes('text-6xl text-positive')
            ui.label('Order Placed Successfully!').classes('text-h5 text-positive')
            self._order_details = ui.column().classes('w-full gap-2')

    def _go_next(self) -> None:
        """Handle next button click."""
        current = self._stepper.current_step_index
        
        if current == 0:
            self._prepare_checkout()
        elif current == 1:
            self._show_payment()
        elif current == 2:
            self._place_order()

    def _go_back(self) -> None:
        """Handle back button click."""
        self._stepper.prev_step()
        self._update_nav_buttons()

    def _update_nav_buttons(self) -> None:
        """Update navigation button visibility."""
        current = self._stepper.current_step_index
        is_last = self._stepper.is_last_step
        
        self._back_btn.visible = not self._stepper.is_first_step
        self._next_btn.visible = not is_last
        self._place_order_btn.visible = is_last

    def _prepare_checkout(self) -> None:
        """Prepare checkout and show pricing."""
        if not self._selected_address_id:
            self.show_error('Please select a delivery address')
            return

        self._spinner.show('Preparing checkout...')
        try:
            self._checkout = self.controller.prepare_checkout(
                self._customer, self._selected_address_id, self._cart
            )
            self._payment_methods = self._checkout.payment_methods
            self._spinner.hide()
            self._render_pricing()
            self._stepper.next_step()
            self._update_nav_buttons()
        except ValueError as e:
            self._spinner.hide()
            self.show_error(str(e))

    def _render_pricing(self) -> None:
        """Render pricing breakdown."""
        self._pricing_container.clear()
        with self._pricing_container:
            order = self._checkout.order
            
            # Hub status
            with ui.row().classes('w-full justify-between'):
                ui.label('Hub Status').classes('text-gray-600')
                status_color = 'text-positive' if self._checkout.hub_status == 'AVAILABLE' else 'text-negative'
                ui.label(self._checkout.hub_status).classes(f'font-medium {status_color}')
            
            # Distance
            with ui.row().classes('w-full justify-between'):
                ui.label('Distance').classes('text-gray-600')
                ui.label(f'{order.distance_km:.1f} km').classes('font-medium')
            
            ui.separator()
            
            # Food subtotal
            with ui.row().classes('w-full justify-between'):
                ui.label('Food Subtotal').classes('text-gray-600')
                ui.label(f'{order.food_subtotal:,.0f} VND').classes('font-medium')
            
            # Delivery fee
            with ui.row().classes('w-full justify-between'):
                ui.label('Delivery Fee').classes('text-gray-600')
                ui.label(f'{order.delivery_fee:,.0f} VND').classes('font-medium')
            
            # Voucher discount
            if order.voucher_discount > 0:
                with ui.row().classes('w-full justify-between text-positive'):
                    ui.label('Voucher Discount')
                    ui.label(f'-{order.voucher_discount:,.0f} VND')
            
            ui.separator()
            
            # Grand total
            with ui.row().classes('w-full justify-between'):
                ui.label('Grand Total').classes('text-h6')
                ui.label(f'{order.grand_total():,.0f} VND').classes('text-h6 text-primary')

    def _apply_voucher(self) -> None:
        """Apply voucher code."""
        code = self._voucher_input.value.strip()
        if not code:
            self.show_error('Enter a voucher code')
            return

        self._spinner.show('Applying voucher...')
        try:
            discount = self.controller.apply_voucher(self._checkout.order, code)
            self._spinner.hide()
            self.show_success(f'Discount applied: {discount:,.0f} VND')
            self._render_pricing()
        except ValueError as e:
            self._spinner.hide()
            self.show_error(str(e))

    def _show_payment(self) -> None:
        """Show payment selection."""
        self._payment_radio_container.clear()
        with self._payment_radio_container:
            self._payment_radio = ui.radio(
                options={m.value: m.value for m in self._payment_methods},
                value=self._payment_methods[0].value
            ).classes('w-full')
            self._payment_radio.on('update:model-value', self._on_payment_change)
            self._selected_payment_method = self._payment_methods[0]
            
            # Show token input for non-COD
            self._token_input.visible = self._selected_payment_method != PaymentMethod.COD

        self._stepper.next_step()
        self._update_nav_buttons()

    def _on_payment_change(self, e) -> None:
        """Handle payment method change."""
        method = PaymentMethod(e.value)
        self._selected_payment_method = method
        self._token_input.visible = method != PaymentMethod.COD

    def _place_order(self) -> None:
        """Submit the order."""
        if not self._selected_payment_method:
            self.show_error('Please select a payment method')
            return

        token = self._token_input.value.strip() if self._selected_payment_method != PaymentMethod.COD else None

        self._spinner.show('Placing order...')
        try:
            order = self.controller.submit_order(self._checkout.order, self._selected_payment_method, token)
            self._spinner.hide()
            if self._on_order_placed:
                self._on_order_placed(order)
            self._render_confirmation(order)
            self._stepper.next_step()
            self._update_nav_buttons()
        except ValueError as e:
            self._spinner.hide()
            self.show_error(str(e))

    def _render_confirmation(self, order: Order) -> None:
        """Render order confirmation."""
        self._confirmation_container.clear()
        with self._confirmation_container:
            ui.label(f'Order ID: {order.order_id}').classes('text-h6 font-mono')
            ui.label(f'Status: {order.state.value}').classes('text-body1')
            ui.label(f'Total: {order.grand_total():,.0f} VND').classes('text-h6 text-primary')
            
            if order.payment and order.payment.method == PaymentMethod.COD:
                Alert.warning('COD pending — shipper will collect cash on delivery.')
            else:
                Alert.success('Payment authorized.')
            
            ui.label(
                'Order is PLACED. Sign in as Hub Staff (/kitchen) to cook & stage it, then Shipper (/shipper) to deliver.'
            ).classes('text-body1 text-gray-600')
            
            with ui.row().classes('w-full justify-center gap-4 mt-6'):
                ui.button('Track Order', on_click=lambda: ui.navigate.to(f'/track/{order.order_id}')).classes('bg-primary text-white')
                ui.button('New Order', on_click=lambda: ui.navigate.to('/menu')).props('outline').classes('text-primary')

    def _edit_cart(self) -> None:
        """Return to the live menu to change quantities."""
        ui.navigate.to('/menu')