"""
Verify OTP Screen (UC1)
=======================

Matches figma/screens/verify-otp.html:
- 420px max-width centered card
- Hero gradient backdrop
- Stepper: Account Info → Verify OTP (step 2 active)
- 6-digit OTP input boxes
- Resend timer
- Verify button
"""

from collections.abc import Callable

from nicegui import ui

from ..base_components import Card, DecorativeBackdrop, Stepper
from ..theme import Theme


class VerifyOTPScreen:
    """
    Verify OTP Screen component.

    Usage:
        VerifyOTPScreen(
            on_verify=handle_verify,
            on_resend=handle_resend,
            on_back=navigate_back
        )
    """

    def __init__(
        self,
        on_verify: Callable | None = None,
        on_resend: Callable | None = None,
        on_back: Callable | None = None,
        classes: str = '',
    ):
        self.on_verify = on_verify
        self.on_resend = on_resend
        self.on_back = on_back
        self.classes = classes
        self._container: ui.element | None = None
        self._otp_inputs: list[ui.input] = []

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen {self.classes}')
        self._container.__enter__()

        # Decorative backdrop
        DecorativeBackdrop(variant='registration')

        # Main OTP card - 420px max-width
        with ui.column().classes('w-full max-w-[420px] mx-auto my-8 sm:my-12 px-4'), \
             Card(variant='default', padding=True) as card:
            card.__enter__()

            # Header with back button
                with ui.row().classes('w-full items-center justify-between mb-4'):
                    ui.button(icon='arrow_back', on_click=lambda: self.on_back() if self.on_back else None).props(
                        'flat round dense'
                    ).classes(f'text-[{Theme.TEXT_SECONDARY}] hover:bg-[{Theme.MUTED_BG}]')

                    with ui.column().classes('flex-1 items-center gap-2'):
                        ui.label('Verify Your Account').classes(f'{Theme.TEXT_H3} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                        ui.label('Enter the 6-digit code sent to your phone').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')

                # Stepper - step 2 active
                Stepper(steps=['Account Info', 'Verify OTP'], current=1)

                # OTP Input boxes
                with ui.column().classes('w-full gap-4 mt-6'):
                    ui.label('One-Time Password').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}]')

                    with ui.row().classes('w-full justify-center gap-2'):
                        for i in range(6):
                            inp = ui.input(
                                placeholder='',
                                validation={'Max 1 digit': lambda v: len(v) <= 1}
                            ).props('type=tel maxlength=1 dense outlined square').classes(
                                f'w-12 h-14 text-center {Theme.TEXT_H2} font-extrabold text-[{Theme.TEXT_PRIMARY}] '
                                f'{Theme.INPUT_BASE} {Theme.INPUT_FOCUS}'
                            ).style('font-size: 24px;')
                            self._otp_inputs.append(inp)

                            # Auto-focus next input
                            def make_handler(idx: int):
                                def handler(e):
                                    if e.value and idx < 5:
                                        self._otp_inputs[idx + 1].focus()
                                return handler

                            inp.on('update:model-value', make_handler(i))

                    # Resend timer
                    with ui.row().classes('w-full justify-center gap-1 mt-4'):
                        ui.label('Didn\'t receive the code?').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                        self._resend_btn = ui.button('Resend in 00:30', on_click=lambda: self.on_resend() if self.on_resend else None).props(
                            'flat'
                        ).classes(f'{Theme.TEXT_BODY_SM} font-extrabold').style(f'color: {Theme.TEXT_MUTED};')
                        self._resend_btn.props('disabled')

                    # Verify button
                    ui.button(
                        'Verify & Continue',
                        on_click=lambda: self.on_verify(self._get_otp()) if self.on_verify else None,
                        icon='verified'
                    ).classes(
                        f'w-full {Theme.get_button_classes("primary", "lg", True)} py-3 text-base mt-6'
                    ).style('font-size: 14px; padding-top: 14px; padding-bottom: 14px;')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)

    def _get_otp(self) -> str:
        return ''.join(inp.value or '' for inp in self._otp_inputs)

    def start_resend_timer(self, seconds: int = 30):
        """Start the resend countdown timer."""
        # This would be implemented with a timer in the actual view
