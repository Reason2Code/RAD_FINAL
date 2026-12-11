"""Confirmation dialog component."""
from collections.abc import Callable
from nicegui import ui
from ..theme import Theme


class ConfirmDialog:
    """
    Confirmation dialog component.

    Usage:
        ConfirmDialog(
            title='Delete Item?',
            message='This action cannot be undone.',
            on_confirm=handle_delete,
            variant='danger'
        )
    """

    def __init__(
        self,
        title: str,
        message: str,
        on_confirm: Callable | None = None,
        on_cancel: Callable | None = None,
        confirm_text: str = 'Confirm',
        cancel_text: str = 'Cancel',
        variant: str = 'primary',
        classes: str = '',
    ):
        self.title = title
        self.message = message
        self.on_confirm = on_confirm
        self.on_cancel = on_cancel
        self.confirm_text = confirm_text
        self.cancel_text = cancel_text
        self.variant = variant
        self.classes = classes
        self._dialog: ui.dialog | None = None

    def __enter__(self):
        self._dialog = ui.dialog().classes(self.classes)
        self._dialog.__enter__()

        with ui.card().classes(f'{Theme.MODAL_BASE} p-0'), \
             ui.column().classes('w-full gap-0'):
                # Header
                with ui.element('div').classes('w-full px-5 py-4 border-b border-[#e2e6ee]'):
                    ui.label(self.title).classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                # Body
                with ui.element('div').classes('w-full px-5 py-4'):
                    ui.label(self.message).classes(f'{Theme.TEXT_BODY} text-[{Theme.TEXT_SECONDARY}]')

                # Actions
                with ui.element('div').classes('w-full px-5 py-4 border-t border-[#e2e6ee] bg-[#f8f9fb]'), \
                     ui.row().classes('w-full justify-end gap-3'):
                        ui.button(
                            self.cancel_text,
                            on_click=lambda: (self.on_cancel() if self.on_cancel else None, self._dialog.close() if self._dialog else None)
                        ).classes(Theme.get_button_classes('outline', 'md', False))
                        ui.button(
                            self.confirm_text,
                            on_click=lambda: (self.on_confirm() if self.on_confirm else None, self._dialog.close() if self._dialog else None)
                        ).classes(Theme.get_button_classes(self.variant, 'md', False))

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._dialog:
            self._dialog.__exit__(exc_type, exc_val, exc_tb)

    def open(self):
        if self._dialog:
            self._dialog.open()
