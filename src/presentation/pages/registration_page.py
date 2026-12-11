"""Registration page for UC #1 using new component architecture (author: 524H0003)."""
from __future__ import annotations

from nicegui import ui
from typing import Optional

from ..components.base_page import BasePage
from ..components.layout import Layout
from ..components.ui_components import Card, Form, FormField, Alert, LoadingSpinner, Stepper, DecorativeBackdrop
from src.controllers.customer_controller import CustomerAccountController
from src.domain.entities.customer_account import CustomerAccount
from src.domain.entities.customer_address import CustomerAddress
from src.domain.entities.customer_enums import AddressType
from src.controllers.address_dto import AddressDTO


class RegistrationPage(BasePage):
    """Registration page with stepper-based flow."""

    def __init__(self, layout: Layout, controller: CustomerAccountController, on_complete: callable = None):
        super().__init__(layout)
        self.controller = controller
        self.on_complete = on_complete
        self._customer: Optional[CustomerAccount] = None
        self._spinner = LoadingSpinner()
        self._stepper: Optional[Stepper] = None

    def build(self) -> None:
        """Build the registration page."""
        with ui.column().classes('w-full max-w-xl mx-auto py-6 px-4 gap-4'):
            # Decorative background elements
            DecorativeBackdrop.create()

            # Header
            with ui.column().classes('w-full items-center text-center gap-2 mb-4'):
                # Icon circle with Figma styling
                with ui.card().classes('w-16 h-16 mx-auto flex items-center justify-center rounded-full bg-[#fff2eb] border border-[#f7cbb2] shadow-sm'):
                    ui.icon('person_add').classes('text-3xl text-[#b84405]')
                ui.label('Welcome to SaigonBite').classes('text-h4 font-bold text-[#161a22]')
                ui.label('Create your account to start ordering').classes('text-body1 text-[#4b5565]')

            # Stepper for registration flow
            self._stepper = Stepper(
                steps=['Account Info', 'Verify OTP', 'Add Address'],
                classes='w-full'
            )
            with self._stepper:
                # Step 1: Account Info
                with self._stepper.get_panel(0):
                    self._build_account_step()

                # Step 2: OTP Verification
                with self._stepper.get_panel(1):
                    self._build_otp_step()

                # Step 3: Add Address
                with self._stepper.get_panel(2):
                    self._build_address_step()

            # Navigation buttons
            with ui.row().classes('w-full justify-between items-center mt-4'):
                self._back_btn = ui.button('Back', on_click=self._go_back).props('flat no-caps').classes('text-gray-600 h-11 rounded-lg')
                self._next_btn = ui.button('Next', on_click=self._go_next).props('unelevated no-caps').classes('bg-[#b84405] text-white h-11 rounded-lg font-semibold px-8')
            with ui.row().classes('w-full justify-center mt-2'):
                ui.button(
                    'Already have an account? Back to Sign In',
                    on_click=lambda: ui.navigate.to('/login'),
                ).props('flat no-caps').classes('text-sm text-[#0c589c]')
            self._update_nav_buttons()

    def _build_account_step(self) -> None:
        """Build account information step."""
        with Card('Account Information', 'Choose your account type and enter details', classes='w-full p-6 rounded-xl shadow-sm border border-gray-100'):
            # Account type selector
            with ui.row().classes('w-full gap-4'):
                self._account_type = ui.radio(
                    options={'local': 'Local Resident (+84 phone)', 'tourist': 'Foreign Tourist (passport + hotel)'},
                    value='local'
                ).classes('w-full')
                self._account_type.props('inline')

            # Dynamic form based on account type
            self._account_form_container = ui.column().classes('w-full gap-4 mt-4')
            self._update_account_form()
            self._account_type.on('update:model-value', self._update_account_form)

    def _update_account_form(self) -> None:
        """Update form fields based on account type."""
        self._account_form_container.clear()
        with self._account_form_container:
            is_local = self._account_type.value == 'local'
            input_classes = 'w-full'

            # Common fields
            self._name_input = ui.input('Full Name', placeholder='Enter your full name').classes(input_classes)
            self._name_input.props('required outlined')
            self._password_input = ui.input('Password', placeholder='Create a password', password=True).classes(input_classes)
            self._password_input.props('required outlined')

            if is_local:
                self._phone_input = ui.input('Phone Number', placeholder='+84 90 123 4567').classes(input_classes)
                self._phone_input.props('required outlined')
            else:
                self._email_input = ui.input('Email', placeholder='your@email.com').classes(input_classes)
                self._email_input.props('required outlined type=email')
                self._passport_input = ui.input('Passport Number', placeholder='Passport number').classes(input_classes)
                self._passport_input.props('required outlined')
                self._hotel_input = ui.input('Hotel Address', placeholder='Hotel name and address').classes(input_classes)
                self._hotel_input.props('required outlined')

    def _build_otp_step(self) -> None:
        """Build OTP verification step."""
        with Card('Verify Your Account', 'Enter the 6-digit code sent to your contact', classes='w-full p-6 rounded-xl shadow-sm border border-gray-100'):
            self._otp_input = ui.input('OTP Code', placeholder='123456').classes('w-full text-center text-xl tracking-widest')
            self._otp_input.props('required outlined maxlength=6')

            with ui.row().classes('w-full justify-center gap-3 mt-4'):
                ui.button('Resend OTP', on_click=self._resend_otp).props('flat no-caps').classes('text-[#0c589c]')
                ui.button('Verify', on_click=self._verify_otp).props('unelevated no-caps').classes('bg-[#b84405] text-white px-6')

            self._otp_status = ui.label('').classes('text-center text-sm mt-2')

    def _build_address_step(self) -> None:
        """Build address entry step."""
        with Card('Delivery Address', 'Add your default delivery address', classes='w-full p-6 rounded-xl shadow-sm border border-gray-100'):
            with Form(on_submit=self._save_address) as form:
                form.add_field(FormField('street', 'Street Address', 'text', required=True, placeholder='123 Le Loi Street'))
                form.add_field(FormField('district', 'District', 'text', required=True, placeholder='District 1'))
                form.add_field(FormField('location_type', 'Location Type', 'select', required=True, 
                    options={t.value: t.value for t in AddressType}, value=AddressType.HOME.value))
                form.add_field(FormField('note', 'Delivery Note (optional)', 'textarea', placeholder='e.g., Ring doorbell twice'))
                form.add_submit_button('Save Address & Continue', classes='w-full mt-4 bg-[#A33900] text-white h-12 rounded-lg font-semibold')

            # Address list
            self._address_list_container = ui.column().classes('w-full mt-6')
            self._refresh_address_list()

    def _go_next(self) -> None:
        """Handle next button click."""
        if self._stepper.current_step_index == 0:
            self._handle_register()
        elif self._stepper.current_step_index == 1:
            self._verify_otp()
        elif self._stepper.current_step_index == 2:
            # On last step, form handles submission
            pass

    def _go_back(self) -> None:
        """Handle back button click."""
        self._stepper.prev_step()
        self._update_nav_buttons()

    def _update_nav_buttons(self) -> None:
        """Update navigation button visibility."""
        self._back_btn.visible = not self._stepper.is_first_step
        self._next_btn.visible = not self._stepper.is_last_step

    def _handle_register(self) -> None:
        """Handle account registration."""
        name = self._name_input.value.strip()
        password = self._password_input.value.strip()

        if not name or not password:
            self.show_error('Full name and password are required')
            return

        self._spinner.show('Sending verification code...')
        try:
            if self._account_type.value == 'local':
                phone = self._phone_input.value.strip()
                if not phone:
                    self.show_error('Phone number is required')
                    return
                self._customer = self.controller.register_local(name, phone, password)
                self._otp_status.set_text(f'OTP sent to {phone}. Check your messages.')
            else:
                email = self._email_input.value.strip()
                passport = self._passport_input.value.strip()
                hotel = self._hotel_input.value.strip()
                if not email or not passport or not hotel:
                    self.show_error('Email, passport, and hotel are required')
                    return
                self._customer = self.controller.register_tourist(name, email, passport, hotel, password)
                self._otp_status.set_text(f'OTP sent to {email}. Check your inbox.')

            self.show_success('Verification code sent! Enter the OTP below to activate your account.')
            self._stepper.next_step()
            self._update_nav_buttons()
        except Exception as e:
            self.show_error(str(e))
        finally:
            self._spinner.hide()

    def _resend_otp(self) -> None:
        """Resend OTP."""
        if not self._customer:
            return
        self._spinner.show('Resending OTP...')
        try:
            contact = self._customer.contact_identifier()
            self.controller.resend_otp(contact)
            self.show_info('OTP resent!')
        except Exception as e:
            self.show_error(f'Failed to resend OTP: {e}')
        finally:
            self._spinner.hide()

    def _verify_otp(self) -> None:
        """Verify OTP code."""
        otp = self._otp_input.value.strip()
        if not otp:
            self.show_error('OTP is required')
            return

        self._spinner.show('Verifying...')
        try:
            self._customer = self.controller.verify_otp(self._customer.contact_identifier(), otp)
            self.show_success(f'Account activated! Welcome, {self._customer.full_name}')
            self._stepper.next_step()
            self._update_nav_buttons()
        except Exception as e:
            self.show_error(str(e))
        finally:
            self._spinner.hide()

    def _save_address(self, values: dict) -> None:
        """Save delivery address."""
        if not self._customer:
            self.show_error('No customer session')
            return

        self._spinner.show('Saving address...')
        try:
            address = self.controller.add_address(
                self._customer.customer_id,
                AddressDTO(
                    street=values['street'],
                    district=values['district'],
                    location_type=AddressType(values['location_type']),
                    is_default=True,
                    delivery_note=values.get('note', '')
                )
            )
            self._spinner.hide()
            self.show_success(f'Address saved! Default: {address.is_default}')
            self._refresh_address_list()
            
            # If this is the first address, we can complete registration
            addresses = self.controller.list_addresses(self._customer.customer_id)
            if len(addresses) >= 1:
                # Advance stepper and call completion callback
                self._stepper.next_step()
                self._update_nav_buttons()
                if self.on_complete:
                    self.on_complete(self._customer)
        except ValueError as e:
            self._spinner.hide()
            self.show_error(str(e))

    def _refresh_address_list(self) -> None:
        """Refresh the address list display."""
        if not self._customer:
            return
        
        self._address_list_container.clear()
        with self._address_list_container:
            addresses = self.controller.list_addresses(self._customer.customer_id)
            if addresses:
                ui.label('Your Addresses').classes('text-h6 mb-2')
                for addr in addresses:
                    with ui.card().classes('w-full p-4 mb-2'):
                        with ui.row().classes('w-full items-center justify-between'):
                            with ui.column():
                                ui.label(f'{addr.street}, {addr.district}').classes('font-medium')
                                ui.label(f'{addr.location_type.value} • {"Default" if addr.is_default else ""}').classes('text-sm text-gray-500')
                            ui.button(icon='edit', on_click=lambda a=addr: self._edit_address(a)).props('flat dense')
                            ui.button(icon='delete', on_click=lambda a=addr: self._delete_address(a)).props('flat dense color=negative')
            else:
                ui.label('No addresses yet').classes('text-gray-500 text-center py-4')

    def _edit_address(self, address: CustomerAddress) -> None:
        """Open inline edit dialog for an existing address."""
        if not self._customer:
            return
        with ui.dialog() as dialog, ui.card().classes('w-96 p-4 gap-3'):
            ui.label('Edit Address').classes('text-h6')
            street_in = ui.input('Street', value=address.street).classes('w-full')
            district_in = ui.input('District', value=address.district).classes('w-full')
            note_in = ui.input('Delivery Note', value=address.delivery_note).classes('w-full')

            def _save() -> None:
                try:
                    self.controller.update_address(
                        self._customer.customer_id,
                        address.address_id,
                        street=street_in.value.strip(),
                        district=district_in.value.strip(),
                        delivery_note=note_in.value.strip(),
                    )
                    dialog.close()
                    self.show_success('Address updated!')
                    self._refresh_address_list()
                except ValueError as exc:
                    self.show_error(str(exc))

            with ui.row().classes('w-full justify-end gap-2'):
                ui.button('Cancel', on_click=dialog.close).props('flat')
                ui.button('Save', on_click=_save).classes('bg-primary text-white')
        dialog.open()

    def _delete_address(self, address: CustomerAddress) -> None:
        """Soft-archive an address."""
        if not self._customer:
            return
        try:
            self.controller.archive_address(self._customer.customer_id, address.address_id)
            self.show_success('Address archived!')
            self._refresh_address_list()
        except ValueError as exc:
            self.show_error(str(exc))