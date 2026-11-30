"""Delivery address management view for UC #1 (author: 524H0003)."""
from __future__ import annotations

from collections.abc import Callable

from nicegui import ui

from ..controllers.address_dto import AddressDTO
from ..controllers.customer_controller import CustomerAccountController
from ..domain.entities.customer_account import CustomerAccount
from ..domain.entities.customer_enums import AddressType


class AddressManagementView:
    """Boundary for managing a customer's delivery addresses (NiceGUI)."""

    def __init__(
        self,
        controller: CustomerAccountController,
        on_continue: Callable[[], None] | None = None,
    ):
        self.controller = controller
        self.on_continue = on_continue or (lambda: ui.navigate.to('/checkout'))
        self._customer: CustomerAccount | None = None
        self._addresses_container = None

    def build(self, customer: CustomerAccount) -> None:
        """Build the dedicated delivery address management page."""
        self._customer = customer

        with ui.column().classes('w-full max-w-3xl mx-auto p-4 gap-4'):
            ui.label('Delivery Addresses').classes('text-h5 text-center')

            with ui.card().classes('w-full p-4'):
                ui.label('Add Delivery Address').classes('text-h6 mb-2')
                self._street_input = ui.input('Street').classes('w-full')
                self._district_input = ui.input('District').classes('w-full')
                self._location_select = ui.select(
                    options={t.value: t.value for t in AddressType},
                    value=AddressType.HOME.value,
                    label='Location type',
                ).classes('w-full')
                self._note_input = ui.input('Delivery note (optional)').classes('w-full')
                ui.button('Save Address', on_click=self._handle_add_address).classes(
                    'w-full mt-4 bg-primary text-white'
                )

            with ui.card().classes('w-full p-4'):
                ui.label('Your Addresses').classes('text-h6 mb-2')
                self._addresses_container = ui.column().classes('w-full gap-2')
                self._refresh_addresses()

            ui.button('Continue to Order', on_click=self._on_continue).classes(
                'w-full bg-positive text-white'
            )

    def _handle_add_address(self) -> None:
        """Save a new delivery address for the active customer."""
        if self._customer is None:
            ui.notify('Please register first', type='negative')
            return

        street = self._street_input.value.strip()
        district = self._district_input.value.strip()
        if not street or not district:
            ui.notify('Street and district are required', type='negative')
            return

        try:
            address = self.controller.add_address(
                self._customer.customer_id,
                AddressDTO(
                    street=street,
                    district=district,
                    location_type=AddressType(self._location_select.value),
                    is_default=False,
                    delivery_note=self._note_input.value.strip(),
                ),
            )
            ui.notify(f'Address saved (ID: {address.address_id[:8]}...). Default: {address.is_default}')
            self._street_input.value = ''
            self._district_input.value = ''
            self._note_input.value = ''
            self._refresh_addresses()
        except ValueError as e:
            ui.notify(str(e), type='negative')

    def _refresh_addresses(self) -> None:
        """Re-render the address list with default/archive actions."""
        if self._addresses_container is None or self._customer is None:
            return

        self._addresses_container.clear()
        addresses = self.controller.list_addresses(self._customer.customer_id)
        if not addresses:
            with self._addresses_container:
                ui.label('No delivery address yet.').classes('text-negative')
            return

        for address in addresses:
            with self._addresses_container:
                with ui.row().classes('w-full items-center justify-between border-b q-py-2'):
                    label = f'{address.street}, {address.district} [{address.location_type.value}]'
                    if address.is_default:
                        label += ' ★ DEFAULT'
                    ui.label(label).classes('text-body1')

                    with ui.row().classes('gap-2'):
                        if not address.is_default:
                            ui.button(
                                'Set default',
                                on_click=lambda address_id=address.address_id: self._set_default(address_id),
                            ).props('dense outline')
                        ui.button(
                            'Archive',
                            on_click=lambda address_id=address.address_id: self._archive_address(address_id),
                        ).props('dense outline color=negative')

    def _set_default(self, address_id: str) -> None:
        """Mark the selected address as the default delivery address."""
        if self._customer is None:
            return
        try:
            self.controller.update_address(self._customer.customer_id, address_id, is_default=True)
            ui.notify('Default delivery address updated')
            self._refresh_addresses()
        except ValueError as e:
            ui.notify(str(e), type='negative')

    def _archive_address(self, address_id: str) -> None:
        """Archive the selected delivery address."""
        if self._customer is None:
            return
        try:
            self.controller.archive_address(self._customer.customer_id, address_id)
            ui.notify('Delivery address archived')
            self._refresh_addresses()
        except ValueError as e:
            ui.notify(str(e), type='negative')

    def _on_continue(self) -> None:
        """Continue to the checkout page."""
        self.on_continue()
