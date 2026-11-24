"""Registration NiceGUI view for UC #1 (author: 524H0003)."""
from __future__ import annotations

from nicegui import ui

from ..controllers.address_dto import AddressDTO
from ..controllers.customer_controller import CustomerAccountController
from ..domain.entities.customer_account import CustomerAccount
from ..domain.entities.customer_address import CustomerAddress
from ..domain.entities.customer_enums import AddressType


class RegistrationView:
    """Boundary for UC #1: customer registration and address management (NiceGUI)."""

    def __init__(self, controller: CustomerAccountController):
        self.controller = controller
        self._customer: CustomerAccount | None = None

    def build(self) -> None:
        """Build the registration UI."""
        with ui.column().classes('w-full max-w-md mx-auto p-4 gap-4'):
            ui.label('SaigonBite Customer Registration').classes('text-h4 text-center')
            
            with ui.card().classes('w-full p-4'):
                ui.label('Account Type').classes('text-h6 mb-2')
                self._type_select = ui.select(
                    options={'local': 'Local Resident (+84 phone)', 'tourist': 'Foreign Tourist (passport + hotel)'},
                    value='local',
                    label='Select type'
                ).classes('w-full')

                self._name_input = ui.input('Full name').classes('w-full')
                self._password_input = ui.input('Password', password=True).classes('w-full')

                # Local fields
                with ui.column().classes('w-full') as self._local_fields:
                    self._phone_input = ui.input('Phone (+84, e.g., 0901234567)').classes('w-full')

                # Tourist fields
                with ui.column().classes('w-full') as self._tourist_fields:
                    self._email_input = ui.input('Email').classes('w-full')
                    self._passport_input = ui.input('Passport number').classes('w-full')
                    self._hotel_input = ui.input('Hotel address').classes('w-full')

                self._type_select.on('update:model-value', self._toggle_fields)
                self._toggle_fields()

                ui.button('Register', on_click=self._handle_register).classes('w-full mt-4 bg-primary text-white')

            # OTP verification section (initially hidden)
            with ui.card().classes('w-full p-4') as self._otp_card:
                self._otp_card.visible = False
                ui.label('Verify OTP').classes('text-h6 mb-2')
                self._otp_input = ui.input('Enter 6-digit OTP').classes('w-full')
                ui.button('Verify', on_click=self._handle_verify_otp).classes('w-full mt-4 bg-primary text-white')

            # Address section (initially hidden)
            with ui.card().classes('w-full p-4') as self._address_card:
                self._address_card.visible = False
                ui.label('Add Delivery Address').classes('text-h6 mb-2')
                self._street_input = ui.input('Street').classes('w-full')
                self._district_input = ui.input('District').classes('w-full')
                self._location_select = ui.select(
                    options={t.value: t.value for t in AddressType},
                    value=AddressType.HOME.value,
                    label='Location type'
                ).classes('w-full')
                self._note_input = ui.input('Delivery note (optional)').classes('w-full')
                ui.button('Save Address', on_click=self._handle_add_address).classes('w-full mt-4 bg-primary text-white')

            # Address list (initially hidden)
            with ui.card().classes('w-full p-4') as self._address_list_card:
                self._address_list_card.visible = False
                ui.label('Your Addresses').classes('text-h6 mb-2')
                self._address_table = ui.table(
                    columns=[
                        {'name': 'street', 'label': 'Street', 'field': 'street'},
                        {'name': 'district', 'label': 'District', 'field': 'district'},
                        {'name': 'type', 'label': 'Type', 'field': 'type'},
                        {'name': 'default', 'label': 'Default', 'field': 'default'},
                    ],
                    rows=[],
                ).classes('w-full')

    def _toggle_fields(self) -> None:
        """Show/hide fields based on account type."""
        is_local = self._type_select.value == 'local'
        self._local_fields.visible = is_local
        self._tourist_fields.visible = not is_local

    def _handle_register(self) -> None:
        """Handle registration button click."""
        name = self._name_input.value.strip()
        password = self._password_input.value.strip()

        if not name or not password:
            ui.notify('Full name and password are required', type='negative')
            return

        try:
            if self._type_select.value == 'local':
                phone = self._phone_input.value.strip()
                if not phone:
                    ui.notify('Phone number is required', type='negative')
                    return
                self._customer = self.controller.register_local(name, phone, password)
                ui.notify(f'OTP sent to {phone}. Check your messages.')
            else:
                email = self._email_input.value.strip()
                passport = self._passport_input.value.strip()
                hotel = self._hotel_input.value.strip()
                if not email or not passport or not hotel:
                    ui.notify('Email, passport, and hotel are required', type='negative')
                    return
                self._customer = self.controller.register_tourist(name, email, passport, hotel, password)
                ui.notify(f'OTP sent to {email}. Check your inbox.')

            # Show OTP section
            self._otp_card.visible = True
        except ValueError as e:
            ui.notify(str(e), type='negative')

    def _handle_verify_otp(self) -> None:
        """Handle OTP verification."""
        otp = self._otp_input.value.strip()
        if not otp:
            ui.notify('OTP is required', type='negative')
            return

        try:
            self._customer = self.controller.verify_otp(self._customer.contact_identifier(), otp)
            ui.notify(f'Account activated! Welcome, {self._customer.full_name}')
            self._otp_card.visible = False
            self._address_card.visible = True
        except ValueError as e:
            ui.notify(str(e), type='negative')

    def _handle_add_address(self) -> None:
        """Handle add address button click."""
        street = self._street_input.value.strip()
        district = self._district_input.value.strip()
        location_type = AddressType(self._location_select.value)
        note = self._note_input.value.strip()

        if not street or not district:
            ui.notify('Street and district are required', type='negative')
            return

        try:
            address = self.controller.add_address(
                self._customer.customer_id,
                AddressDTO(street=street, district=district, location_type=location_type, is_default=True, delivery_note=note),
            )
            ui.notify(f'Address saved (ID: {address.address_id[:8]}...). Default: {address.is_default}')
            self._refresh_address_list()
            self._address_list_card.visible = True
        except ValueError as e:
            ui.notify(str(e), type='negative')

    def _refresh_address_list(self) -> None:
        """Refresh the address table."""
        addresses = self.controller.list_addresses(self._customer.customer_id)
        rows = []
        for addr in addresses:
            rows.append({
                'street': addr.street,
                'district': addr.district,
                'type': addr.location_type.value,
                'default': '★' if addr.is_default else '',
            })
        self._address_table.rows = rows
        self._address_table.update()
