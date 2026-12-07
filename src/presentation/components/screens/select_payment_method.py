"""
Select Payment Method Screen (UC3)
==================================

Matches figma/screens/select-payment-method.html:
- 1140px max-width
- Payment method cards with radio selection
- COD, Card, E-Wallet options
- Continue button
"""

from collections.abc import Callable

from nicegui import ui

from ..base_components import Card, Stepper
from ..theme import Theme


class SelectPaymentMethodScreen:
    """
    Select Payment Method Screen component.

    Usage:
        SelectPaymentMethodScreen(
            on_continue=handle_continue,
            on_back=handle_back,
            order_total=0
        )
    """

    def __init__(
        self,
        on_continue: Callable | None = None,
        on_back: Callable | None = None,
        order_total: int = 0,
        classes: str = '',
    ):
        self.on_continue = on_continue
        self.on_back = on_back
        self.order_total = order_total
        self.classes = classes
        self._container: ui.element | None = None
        self._selected_method = 'cod'

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        with ui.column().classes('w-full max-w-[1140px] mx-auto px-4 sm:px-5 py-4 sm:py-6'):
            # Stepper
            Stepper(steps=['Address', 'Payment', 'Review'], current=1)

            # Header
            with ui.column().classes('w-full gap-1 mb-6'):
                ui.label('Select Payment Method').classes(f'{Theme.TEXT_H3} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                ui.label('Choose how you want to pay').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')

            with ui.row().classes('w-full gap-6 flex-wrap'):
                # Left - Payment methods
                with ui.column().classes('flex-1 min-w-[400px] gap-4'):
                    payment_methods = [
                        {
                            'id': 'cod',
                            'title': 'Cash on Delivery (COD)',
                            'desc': 'Pay with cash when your order is delivered',
                            'icon': 'payments',
                            'badge': 'Recommended',
                            'badge_variant': 'success',
                        },
                        {
                            'id': 'card',
                            'title': 'Credit / Debit Card',
                            'desc': 'Visa, Mastercard, JCB, American Express',
                            'icon': 'credit_card',
                            'badge': '',
                            'badge_variant': '',
                        },
                        {
                            'id': 'wallet',
                            'title': 'E-Wallet',
                            'desc': 'MoMo, ZaloPay, VNPay, ShopeePay',
                            'icon': 'account_balance_wallet',
                            'badge': '',
                            'badge_variant': '',
                        },
                    ]

                    for method in payment_methods:
                        is_selected = method['id'] == self._selected_method
                        self._render_payment_method(method, is_selected)

                # Right - Order summary
                with ui.column().classes('w-full sm:w-[380px] gap-4'), \
                     Card(variant='default', padding=True) as card:
                    card.__enter__()
                    card.style(f'border-top: 3px solid {Theme.PRIMARY};')

                    ui.label('Order Summary').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}] mb-4')

                        with ui.column().classes('w-full gap-3'):
                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label('Order Total').classes(f'{Theme.TEXT_BODY} text-[{Theme.TEXT_SECONDARY}]')
                                ui.label(f'₫ {self.order_total:,}').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                            ui.element('div').classes('w-full h-px').style(f'background: {Theme.BORDER_LIGHT};')

                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label('Amount to Pay').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                ui.label(f'₫ {self.order_total:,}').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                        # Continue button
                        ui.button(
                            'Continue to Review',
                            on_click=lambda: self.on_continue(self._selected_method) if self.on_continue else None,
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

    def _render_payment_method(self, method: dict, is_selected: bool):
        """Render a payment method card."""
        with ui.element('div').classes(
            f'w-full p-4 rounded-[10px] border cursor-pointer transition-all '
            f'{"border-[{Theme.PRIMARY}] bg-[{Theme.PRIMARY_SOFT}]" if is_selected else "border-[{Theme.BORDER_LIGHT}] hover:border-[{Theme.PRIMARY}] hover:bg-[{Theme.PRIMARY_SOFT}]"}'
        ).on('click', lambda m=method['id']: self._select_method(m)), \
             ui.row().classes('w-full items-center justify-between gap-4'), \
             ui.row().classes('items-center gap-4'):
                    # Icon
                    ui.element('div').classes(
                        f'w-12 h-12 rounded-[10px] flex items-center justify-center '
                        f'{"bg-[{Theme.PRIMARY}]" if is_selected else f"bg-[{Theme.SUBTLE_BG}]"}'
                    ).style(f'color: {Theme.PRIMARY if is_selected else Theme.TEXT_SECONDARY};') \
                        .add(ui.icon(method['icon'], size='lg'))

                    # Info
                    with ui.column().classes('gap-0.5'):
                        with ui.row().classes('items-center gap-2'):
                            ui.label(method['title']).classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                            if method['badge']:
                                badge_colors = {
                                    'success': (Theme.SUCCESS_BG, Theme.SUCCESS_TEXT),
                                    'warning': (Theme.WARNING_BG, Theme.WARNING_TEXT),
                                    'info': (Theme.INFO_BG, Theme.INFO_TEXT),
                                }
                                bg, text = badge_colors.get(method['badge_variant'], badge_colors['success'])
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center;
                                        padding: 2px 6px;
                                        background: {bg};
                                        border: 1px solid {bg};
                                        border-radius: 999px;
                                        color: {text};
                                        font-size: 10px;
                                        font-weight: 700;
                                    ">{method['badge']}</span>
                                ''')

                        ui.label(method['desc']).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')

                # Radio
                if is_selected:
                    ui.icon('check_circle', size='xl').classes(f'text-[{Theme.PRIMARY}]')
                else:
                    ui.icon('radio_button_unchecked', size='xl').classes(f'text-[{Theme.TEXT_MUTED}]')

    def _select_method(self, method_id: str):
        self._selected_method = method_id
        # In a real implementation, this would trigger a UI update