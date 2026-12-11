"""
Delivery Addresses Management Screen (UC3)
==========================================

Matches figma/screens/delivery-addresses-management.html:
- 820px max-width
- Address list with cards
- Add new address button
- Set default, edit, delete actions
"""

from collections.abc import Callable

from nicegui import ui

from ..base_components import Card
from ..theme import Theme
from ..uc14_components import StatusBadge


class DeliveryAddressesScreen:
    """
    Delivery Addresses Management Screen component.

    Usage:
        DeliveryAddressesScreen(
            on_add=handle_add_address,
            on_edit=handle_edit_address,
            on_delete=handle_delete_address,
            on_set_default=handle_set_default,
            addresses=[...]
        )
    """

    def __init__(
        self,
        on_add: Callable | None = None,
        on_edit: Callable | None = None,
        on_delete: Callable | None = None,
        on_set_default: Callable | None = None,
        addresses: list[dict] | None = None,
        classes: str = '',
    ):
        self.on_add = on_add
        self.on_edit = on_edit
        self.on_delete = on_delete
        self.on_set_default = on_set_default
        self.addresses = addresses or []
        self.classes = classes
        self._container: ui.element | None = None

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        with ui.column().classes('w-full max-w-[820px] mx-auto px-4 sm:px-5 py-4 sm:py-6'):
            # Header
            with ui.row().classes('w-full items-center justify-between mb-6'):
                with ui.column().classes('gap-1'):
                    ui.label('Delivery Addresses').classes(f'{Theme.TEXT_H3} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                    ui.label('Manage your saved delivery addresses').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')

                ui.button('Add New Address', on_click=lambda: self.on_add() if self.on_add else None, icon='add').classes(
                    Theme.get_button_classes('primary', 'md', False)
                ).style('font-size: 12.5px; padding: 9px 14px;')

            # Address list
            if not self.addresses:
                # Empty state
                with Card(variant='default', padding=True) as card:
                    card.__enter__()
                    with ui.column().classes('w-full items-center text-center py-12 gap-3'):
                        ui.icon('location_off', size='xl').classes(f'text-[{Theme.TEXT_MUTED}]')
                        ui.label('No Addresses Saved').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                        ui.label('Add your first delivery address to speed up checkout.').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')
                        ui.button('Add Address', on_click=lambda: self.on_add() if self.on_add else None, icon='add').classes(
                            Theme.get_button_classes('primary', 'md', False)
                        ).style('font-size: 12.5px; padding: 9px 14px;')
            else:
                with ui.column().classes('w-full gap-4'):
                    for addr in self.addresses:
                        self._render_address_card(addr)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)

    def _render_address_card(self, addr: dict):
        """Render a single address card."""
        is_default = addr.get('is_default', False)

        with Card(variant='default', padding=True) as card:
            card.__enter__()
            card.style(f'border-left: 4px solid {Theme.PRIMARY if is_default else Theme.BORDER_LIGHT};')

            with ui.row().classes('w-full items-start justify-between gap-4'):
                with ui.column().classes('flex-1 gap-1'):
                    # Name and phone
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

                # Actions
                with ui.row().classes('items-center gap-2'):
                    if not is_default:
                        ui.button('Set Default', on_click=lambda a=addr: self.on_set_default(a) if self.on_set_default else None).props(
                            'flat dense'
                        ).classes(f'{Theme.TEXT_BODY_SM} font-extrabold').style(f'color: {Theme.PRIMARY};')

                    ui.button(icon='edit', on_click=lambda a=addr: self.on_edit(a) if self.on_edit else None).props(
                        'flat round dense'
                    ).classes(f'text-[{Theme.TEXT_MUTED}] hover:bg-[{Theme.MUTED_BG}]')

                    ui.button(icon='delete', on_click=lambda a=addr: self.on_delete(a) if self.on_delete else None).props(
                        'flat round dense'
                    ).classes(f'text-[{Theme.DANGER_TEXT}] hover:bg-[{Theme.DANGER_BG}]')