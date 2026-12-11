"""
Select Delivery Address Screen (UC3)
====================================

Matches figma/screens/select-delivery-address.html:
- 820px max-width
- Address selection with radio cards
- Add new address option
- Continue button
"""

from collections.abc import Callable

from nicegui import ui

from ..base_components import Stepper
from ..theme import Theme
from ..uc14_components import StatusBadge


class SelectDeliveryAddressScreen:
    """
    Select Delivery Address Screen component.

    Usage:
        SelectDeliveryAddressScreen(
            on_continue=handle_continue,
            on_back=handle_back,
            on_add_new=handle_add_new,
            addresses=[...]
        )
    """

    def __init__(
        self,
        on_continue: Callable | None = None,
        on_back: Callable | None = None,
        on_add_new: Callable | None = None,
        addresses: list[dict] | None = None,
        classes: str = '',
    ):
        self.on_continue = on_continue
        self.on_back = on_back
        self.on_add_new = on_add_new
        self.addresses = addresses or []
        self.classes = classes
        self._container: ui.element | None = None
        self._selected_address_id: str | None = None

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        with ui.column().classes('w-full max-w-[820px] mx-auto px-4 sm:px-5 py-4 sm:py-6'):
            # Stepper
            Stepper(steps=['Address', 'Payment', 'Review'], current=0)

            # Header
            with ui.column().classes('w-full gap-1 mb-6'):
                ui.label('Select Delivery Address').classes(f'{Theme.TEXT_H3} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                ui.label('Choose where to deliver your order').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')

            # Address options
            with ui.column().classes('w-full gap-4'):
                for addr in self.addresses:
                    self._render_address_option(addr)

                # Add new address option
                with ui.element('div').classes(
                    f'w-full p-4 rounded-[10px] border-2 border-dashed border-[{Theme.BORDER_MEDIUM}] '
                    f'bg-[{Theme.SUBTLE_BG}] text-center cursor-pointer hover:border-[{Theme.PRIMARY}] hover:bg-[{Theme.PRIMARY_SOFT}] transition-all'
                ).on('click', lambda: self.on_add_new() if self.on_add_new else None), \
                     ui.column().classes('items-center gap-2'):
                    ui.icon('add_location', size='xl').classes(f'text-[{Theme.PRIMARY}]')
                    ui.label('Add New Address').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.PRIMARY}]')
                    ui.label('Enter a new delivery address').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')

            # Continue button
            with ui.column().classes('w-full mt-8'):
                ui.button(
                    'Continue to Payment',
                    on_click=lambda: self.on_continue(self._selected_address_id) if self.on_continue else None,
                    icon='arrow_forward'
                ).classes(
                    f'w-full {Theme.get_button_classes("primary", "lg", True)} py-3 text-base'
                ).style('font-size: 14px; padding-top: 14px; padding-bottom: 14px;').props(
                    'disable' if not self._selected_address_id else ''
                )

                ui.button(
                    'Back',
                    on_click=lambda: self.on_back() if self.on_back else None
                ).props('flat').classes(
                    f'w-full {Theme.TEXT_BODY_SM} font-extrabold mt-3'
                ).style(f'color: {Theme.TEXT_SECONDARY};')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)

    def _render_address_option(self, addr: dict):
        """Render a selectable address card."""
        addr_id = addr.get('id', '')
        is_default = addr.get('is_default', False)
        is_selected = addr_id == self._selected_address_id

        with ui.element('div').classes(
            f'w-full p-4 rounded-[10px] border cursor-pointer transition-all '
            f'{"border-[{Theme.PRIMARY}] bg-[{Theme.PRIMARY_SOFT}]" if is_selected else "border-[{Theme.BORDER_LIGHT}] hover:border-[{Theme.PRIMARY}] hover:bg-[{Theme.SUBTLE_BG}]"}'
        ).on('click', lambda a=addr: self._select_address(a)), \
             ui.row().classes('w-full items-start justify-between gap-4'), \
             ui.column().classes('flex-1 gap-1'):
                    # Name, phone, default badge
                    with ui.row().classes('items-center gap-2 flex-wrap'):
                        ui.label(addr.get('name', '')).classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                        ui.label(addr.get('phone', '')).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                        if is_default:
                            StatusBadge('Default', variant='active', size='sm')

                    # Address
                    ui.label(addr.get('address', '')).classes(f'{Theme.TEXT_BODY} text-[{Theme.TEXT_SECONDARY}]')

                    # Detail
                    if addr.get('detail'):
                        ui.label(addr.get('detail')).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')

                    # Radio indicator
                    if is_selected:
                        ui.icon('check_circle', size='xl').classes(f'text-[{Theme.PRIMARY}]')
                    else:
                        ui.icon('radio_button_unchecked', size='xl').classes(f'text-[{Theme.TEXT_MUTED}]')

    def _select_address(self, addr: dict):
        self._selected_address_id = addr.get('id')
        # In a real implementation, this would trigger a UI update