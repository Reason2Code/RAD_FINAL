"""
Shipper Confirm Pickup Screen (UC10)
====================================

Matches figma/screens/uc10-confirm-pickup.html:
- 430px max-width mobile shell
- Order header with status badge
- Restaurant info card
- Customer info card
- Order items list
- Confirm Pickup button
"""

from collections.abc import Callable

from nicegui import ui

from ..base_components import Card
from ..theme import Theme
from ..uc14_components import StatusBadge


class ShipperConfirmPickupScreen:
    """
    Shipper Confirm Pickup Screen component.

    Usage:
        ShipperConfirmPickupScreen(
            on_confirm=handle_confirm,
            on_back=handle_back,
            order_data={...}
        )
    """

    def __init__(
        self,
        on_confirm: Callable | None = None,
        on_back: Callable | None = None,
        order_data: dict | None = None,
        classes: str = '',
    ):
        self.on_confirm = on_confirm
        self.on_back = on_back
        self.order_data = order_data or {}
        self.classes = classes
        self._container: ui.element | None = None

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        # Mobile shell - 430px max-width
        with ui.column().classes('w-full max-w-[430px] mx-auto my-4 sm:my-8'), \
             ui.element('div').classes(
                'w-full rounded-[18px] '
                'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] overflow-hidden'
            ) as shell:
                shell.__enter__()
                shell.style(f'background: {Theme.BACKGROUND};')

                # Header
                with ui.row().classes('w-full items-center justify-between px-4 py-3 border-b border-[#e2e6ee] bg-white'):
                    ui.button(icon='arrow_back', on_click=lambda: self.on_back() if self.on_back else None).props(
                        'flat round dense'
                    ).classes(f'text-[{Theme.TEXT_SECONDARY}] hover:bg-[{Theme.MUTED_BG}]')

                    with ui.column().classes('flex-1 items-center gap-0'):
                        ui.label('Confirm Pickup').classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                        ui.label('ORD-0001').classes(f'{Theme.TEXT_CAPTION} font-extrabold').style(f'color: {Theme.TEXT_MUTED};')

                    ui.html('''
                        <div style="
                            width: 32px;
                            height: 32px;
                            border-radius: 50%;
                            background: {Theme.PRIMARY};
                            color: white;
                            display: flex;
                            align-items: center;
                            justify-content: center;
                        ">🛵</div>
                    ''')

                # Order status bar
                with ui.element('div').classes('w-full px-4 py-3 bg-white border-b border-[#e2e6ee]'), \
                     ui.row().classes('w-full items-center justify-between'):
                    StatusBadge('READY FOR PICKUP', variant='warning', size='md', dot=True)
                    ui.label('Pick up by 12:30 PM').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                # Content
                with ui.column().classes('w-full p-4 gap-4'):

                    # Restaurant card
                    with Card(variant='default', padding=True) as card:
                        card.__enter__()
                        with ui.column().classes('w-full gap-2'):
                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label('Restaurant').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                StatusBadge('OPEN', variant='active', size='sm')

                            with ui.row().classes('items-center gap-3'):
                                ui.element('div').classes('w-12 h-12 rounded-[10px]').style(f'background: {Theme.PRIMARY_SOFT};')
                                with ui.column().classes('gap-0.5'):
                                    ui.label(self.order_data.get('restaurant_name', 'Pho 10')).classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                    ui.label(self.order_data.get('restaurant_address', '123 Nguyen Hue, D1')).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')

                            with ui.row().classes('w-full items-center justify-between text-sm'):
                                ui.label('Ready Time: <strong>12:15 PM</strong>').classes(f'text-[{Theme.TEXT_SECONDARY}]')
                                ui.label('Distance: <strong>2.3 km</strong>').classes(f'text-[{Theme.TEXT_SECONDARY}]')

                    # Customer card
                    with Card(variant='default', padding=True) as card:
                        card.__enter__()
                        with ui.column().classes('w-full gap-2'):
                            ui.label('Customer').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                            with ui.row().classes('items-center gap-3'):
                                ui.element('div').classes('w-10 h-10 rounded-full').style(f'background: {Theme.PRIMARY_SOFT};')
                                with ui.column().classes('gap-0.5'):
                                    ui.label(self.order_data.get('customer_name', 'Nguyen Van A')).classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                    ui.label(self.order_data.get('customer_phone', '0901 234 567')).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')

                            ui.label(self.order_data.get('customer_address', '456 Le Loi, D1')).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')

                            with ui.row().classes('w-full items-center justify-between text-sm pt-2 border-t border-[#eef0f4]'):
                                ui.label('COD: <strong>₫ 222,500</strong>').classes(f'text-[{Theme.TEXT_SECONDARY}]')
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center;
                                        padding: 2px 8px;
                                        background: {Theme.WARNING_BG};
                                        border: 1px solid {Theme.WARNING_BORDER};
                                        border-radius: 999px;
                                        color: {Theme.WARNING_TEXT};
                                        font-size: 10px;
                                        font-weight: 700;
                                    ">CASH</span>
                                ''')

                    # Order items
                    with Card(variant='default', padding=True) as card:
                        card.__enter__()
                        ui.label('Order Items').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}] mb-3')

                        items = self.order_data.get('items', [
                            {'name': 'Pho Bo', 'qty': 2, 'price': 85000},
                            {'name': 'Spring Rolls', 'qty': 1, 'price': 45000},
                        ])

                        for item in items:
                            with ui.row().classes('w-full items-center justify-between py-2 border-b border-[#eef0f4]'):
                                with ui.column().classes('gap-0.5'):
                                    ui.label(f'{item["name"]} x{item["qty"]}').classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                    ui.label(f'₫ {item["price"]:,} each').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')
                                ui.label(f'₫ {item["price"] * item["qty"]:,}').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                    # Confirm button
                    ui.button(
                        'Confirm Pickup',
                        on_click=lambda: self.on_confirm() if self.on_confirm else None,
                        icon='check'
                    ).classes(
                        f'w-full {Theme.get_button_classes("primary", "md", True)} py-3 text-sm'
                    ).style('font-size: 13px; padding-top: 12px; padding-bottom: 12px;')

                shell.__exit__(None, None, None)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)