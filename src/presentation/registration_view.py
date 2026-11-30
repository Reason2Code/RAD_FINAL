"""Registration NiceGUI view for UC #1 (author: 524H0003)."""
from __future__ import annotations

from collections.abc import Callable

from nicegui import ui

from ..controllers.customer_controller import CustomerAccountController
from ..domain.entities.customer_account import CustomerAccount


class RegistrationView:
    """Boundary for UC #1: customer registration and OTP activation (NiceGUI)."""

    def __init__(
        self,
        controller: CustomerAccountController,
        on_verified: Callable[[CustomerAccount], None] | None = None,
    ):
        self.controller = controller
        self.on_verified = on_verified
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
            if self.on_verified is not None:
                self.on_verified(self._customer)
        except ValueError as e:
            ui.notify(str(e), type='negative')


