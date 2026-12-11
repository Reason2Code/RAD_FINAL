"""
Order Pricing Summary Screen (UC3)
==================================

Matches figma/screens/order-pricing-summary.html:
- 1160px max-width checkout layout
- Left: Order items, delivery info
- Right: Pricing breakdown card
- Payment method selection
"""

from collections.abc import Callable

from nicegui import ui

from ..base_components import Card, Stepper
from ..theme import Theme


class OrderPricingSummaryScreen:
    """
    Order Pricing Summary Screen component.

    Usage:
        OrderPricingSummaryScreen(
            on_continue=handle_continue,
            on_back=handle_back,
            order_data={...}
        )
    """

    def __init__(
        self,
        on_continue: Callable | None = None,
        on_back: Callable | None = None,
        order_data: dict | None = None,
        classes: str = '',
    ):
        self.on_continue = on_continue
        self.on_back = on_back
        self.order_data = order_data or {}
        self.classes = classes
        self._container: ui.element | None = None
        self._selected_payment = 'cod'

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        with ui.column().classes('w-full max-w-[1160px] mx-auto px-4 sm:px-5 py-4 sm:py-6'):
            # Stepper
            Stepper(steps=['Address', 'Payment', 'Review'], current=1)

            with ui.row().classes('w-full gap-6 flex-wrap'):
                # Left column - Order details
                with ui.column().classes('flex-1 min-w-[400px] gap-4'):
                    # Order items
                    with Card(variant='default', padding=True) as card:
                        card.__enter__()
                        ui.label('Order Items').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}] mb-4')

                        items = self.order_data.get('items', [])
                        for item in items:
                            with ui.row().classes('w-full items-center justify-between gap-4 py-3 border-b border-[{Theme.BORDER_LIGHT}]'):
                                with ui.row().classes('items-center gap-3'):
                                    ui.element('div').classes('w-16 h-16 rounded-[10px]').style(f'background: {Theme.SUBTLE_BG};')
                                    with ui.column().classes('gap-0.5'):
                                        ui.label(item.get('name', '')).classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                        ui.label(f'Qty: {item.get("qty", 1)}').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')

                                ui.label(f'₫ {item.get("price", 0):,}').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                    # Delivery info
                    with Card(variant='default', padding=True) as card:
                        card.__enter__()
                        ui.label('Delivery Information').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}] mb-4')

                        addr = self.order_data.get('delivery_address', {})
                        with ui.column().classes('w-full gap-2'):
                            ui.label(addr.get('name', '')).classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                            ui.label(addr.get('phone', '')).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                            ui.label(addr.get('address', '')).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                            if addr.get('detail'):
                                ui.label(addr.get('detail')).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')

                # Right column - Pricing summary
                with ui.column().classes('w-full sm:w-[380px] gap-4'), \
                     Card(variant='default', padding=True) as card:
                    card.__enter__()
                    card.style(f'border-top: 3px solid {Theme.PRIMARY};')

                    ui.label('Order Summary').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}] mb-4')

                    with ui.column().classes('w-full gap-3'):
                        # Subtotal
                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label('Subtotal').classes(f'{Theme.TEXT_BODY} text-[{Theme.TEXT_SECONDARY}]')
                                ui.label(f'₫ {self.order_data.get("subtotal", 0):,}').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                            # Delivery fee
                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label('Delivery Fee').classes(f'{Theme.TEXT_BODY} text-[{Theme.TEXT_SECONDARY}]')
                                fee = self.order_data.get('delivery_fee', 0)
                                if fee == 0:
                                    ui.label('Free').classes(f'{Theme.TEXT_BODY} font-extrabold').style(f'color: {Theme.SUCCESS_TEXT};')
                                else:
                                    ui.label(f'₫ {fee:,}').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                            # Discount
                            discount = self.order_data.get('discount', 0)
                            if discount > 0:
                                with ui.row().classes('w-full items-center justify-between'):
                                    ui.label('Discount').classes(f'{Theme.TEXT_BODY} text-[{Theme.TEXT_SECONDARY}]')
                                    ui.label(f'-₫ {discount:,}').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY} font-extrabold').style(f'color: {Theme.SUCCESS_TEXT};')

                            # Divider
                            ui.element('div').classes('w-full h-px').style(f'background: {Theme.BORDER_LIGHT};')

                            # Total
                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label('Total').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                ui.label(f'₫ {self.order_data.get("total", 0):,}').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                            # Payment method selection
                            ui.element('div').classes('w-full h-px my-4').style(f'background: {Theme.BORDER_LIGHT};')
                            ui.label('Payment Method').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}] mb-3')

                            payment_methods = [
                                ('cod', 'Cash on Delivery', 'Pay when delivered', 'payments'),
                                ('card', 'Credit/Debit Card', 'Visa, Mastercard, JCB', 'credit_card'),
                                ('wallet', 'E-Wallet', 'MoMo, ZaloPay, VNPay', 'account_balance_wallet'),
                            ]

                            for method_id, title, desc, icon in payment_methods:
                                is_selected = method_id == self._selected_payment
                                with ui.element('div').classes(
                                    f'w-full p-3 rounded-[10px] border cursor-pointer transition-all '
                                    f'{"border-[{Theme.PRIMARY}] bg-[{Theme.PRIMARY_SOFT}]" if is_selected else "border-[{Theme.BORDER_LIGHT}] hover:border-[{Theme.PRIMARY}] hover:bg-[{Theme.PRIMARY_SOFT}]"}'
                                ).on('click', lambda m=method_id: self._select_payment(m)), \
                                     ui.row().classes('w-full items-center justify-between'), \
                                     ui.row().classes('items-center gap-3'):
                                        ui.icon(icon, size='lg').classes(f'text-[{Theme.PRIMARY if is_selected else Theme.TEXT_MUTED}]')
                                        with ui.column().classes('gap-0.5'):
                                            ui.label(title).classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                            ui.label(desc).classes(f'{Theme.TEXT_CAPTION} text-[{Theme.TEXT_MUTED}]')

                                        if is_selected:
                                            ui.icon('check_circle', size='lg').classes(f'text-[{Theme.PRIMARY}]')
                                        else:
                                            ui.icon('radio_button_unchecked', size='lg').classes(f'text-[{Theme.TEXT_MUTED}]')

                            # Continue button
                            ui.button(
                                'Continue to Review',
                                on_click=lambda: self.on_continue(self._selected_payment) if self.on_continue else None,
                                icon='arrow_forward'
                            ).classes(
                                f'w-full {Theme.get_button_classes("primary", "lg", True)} py-3 text-base mt-6'
                            ).style('font-size: 14px; padding-top: 14px; padding-bottom: 14px;')

                            # Back button
                            ui.button(
                                'Back to Address',
                                on_click=lambda: self.on_back() if self.on_back else None
                            ).props('flat').classes(
                                f'w-full {Theme.TEXT_BODY_SM} font-extrabold mt-3'
                            ).style(f'color: {Theme.TEXT_SECONDARY};')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)

    def _select_payment(self, method_id: str):
        self._selected_payment = method_id
        # In a real implementation, this would trigger a UI update