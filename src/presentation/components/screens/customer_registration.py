"""
Customer Registration Screen (UC1)
=================================

Matches figma/screens/customer-registration.html:
- 440px max-width centered card
- Hero gradient backdrop
- Stepper: Account Info → Verify OTP
- Form fields with consistent styling
- Primary CTA button
"""

from collections.abc import Callable

from nicegui import ui

from ..base_components import Card, DecorativeBackdrop, FormField, Stepper
from ..theme import Theme


class CustomerRegistrationScreen:
    """
    Customer Registration Screen component.

    Usage:
        CustomerRegistrationScreen(
            on_submit=handle_register,
            on_login_click=navigate_to_login
        )
    """

    def __init__(
        self,
        on_submit: Callable | None = None,
        on_login_click: Callable | None = None,
        classes: str = '',
    ):
        self.on_submit = on_submit
        self.on_login_click = on_login_click
        self.classes = classes
        self._container: ui.element | None = None
        self._form_fields: dict[str, FormField] = {}

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen {self.classes}')
        self._container.__enter__()

        # Decorative backdrop
        DecorativeBackdrop(variant='registration')

        # Main registration card - 440px max-width
        with ui.column().classes('w-full max-w-[440px] mx-auto my-8 sm:my-12 px-4'), \
             Card(variant='default', padding=True) as card:
            card.__enter__()

            # Header
                with ui.column().classes('w-full items-center gap-2 mb-6'):
                    ui.label('Create Account').classes(f'{Theme.TEXT_H3} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                    ui.label('Join our platform to get started').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')

                # Stepper
                Stepper(steps=['Account Info', 'Verify OTP'], current=0)

                # Form
                with ui.column().classes('w-full gap-4 mt-6'):
                    # Full name
                    self._form_fields['full_name'] = FormField(
                        label='Full Name',
                        placeholder='Enter your full name',
                        required=True,
                    )
                    self._form_fields['full_name'].__enter__()

                    # Email
                    self._form_fields['email'] = FormField(
                        label='Email Address',
                        placeholder='Enter your email',
                        type='email',
                        required=True,
                    )
                    self._form_fields['email'].__enter__()

                    # Phone
                    self._form_fields['phone'] = FormField(
                        label='Phone Number',
                        placeholder='Enter your phone number',
                        type='tel',
                        required=True,
                    )
                    self._form_fields['phone'].__enter__()

                    # Password
                    self._form_fields['password'] = FormField(
                        label='Password',
                        placeholder='Create a password',
                        type='password',
                        required=True,
                    )
                    self._form_fields['password'].__enter__()

                    # Confirm password
                    self._form_fields['confirm_password'] = FormField(
                        label='Confirm Password',
                        placeholder='Confirm your password',
                        type='password',
                        required=True,
                    )
                    self._form_fields['confirm_password'].__enter__()

                    # Submit button
                    ui.button(
                        'Create Account',
                        on_click=lambda: self.on_submit(self._get_form_data()) if self.on_submit else None,
                        icon='person_add'
                    ).classes(
                        f'w-full {Theme.get_button_classes("primary", "lg", True)} py-3 text-base mt-2'
                    ).style('font-size: 14px; padding-top: 14px; padding-bottom: 14px;')

                    # Login link
                    with ui.row().classes('w-full justify-center gap-1 mt-4'):
                        ui.label('Already have an account?').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                        ui.button('Sign In', on_click=lambda: self.on_login_click() if self.on_login_click else None).props(
                            'flat'
                        ).classes(f'{Theme.TEXT_BODY_SM} font-extrabold').style(f'color: {Theme.PRIMARY};')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        for field in self._form_fields.values():
            field.__exit__(exc_type, exc_val, exc_tb)
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)

    def _get_form_data(self) -> dict:
        return {key: field.input.value if field.input else '' for key, field in self._form_fields.items()}