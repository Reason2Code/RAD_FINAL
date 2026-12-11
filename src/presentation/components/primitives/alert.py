"""Alert/notification component with semantic variants."""
from collections.abc import Callable
from nicegui import ui
from ..theme import Theme


class Alert:
    """
    Alert/notification component with semantic variants.

    Usage:
        Alert('Success message', variant='success')
        Alert('Error message', variant='danger', dismissible=True, on_dismiss=handle_dismiss)
    """

    def __init__(
        self,
        message: str,
        variant: str = 'info',
        title: str = '',
        dismissible: bool = False,
        on_dismiss: Callable | None = None,
        classes: str = '',
    ):
        self.message = message
        self.variant = variant
        self.title = title
        self.dismissible = dismissible
        self.on_dismiss = on_dismiss
        self.classes = classes
        self._container: ui.element | None = None

    def __enter__(self):
        variant_map = {
            'success': (Theme.SUCCESS_BG, Theme.SUCCESS_TEXT, Theme.SUCCESS_BORDER, 'check_circle'),
            'info': (Theme.INFO_BG, Theme.INFO_TEXT, Theme.INFO_BORDER, 'info'),
            'warning': (Theme.WARNING_BG, Theme.WARNING_TEXT, Theme.WARNING_BORDER, 'warning'),
            'danger': (Theme.DANGER_BG, Theme.DANGER_TEXT, Theme.DANGER_BORDER, 'error'),
        }

        bg, text, border, icon = variant_map.get(self.variant, variant_map['info'])

        self._container = ui.element('div').classes(
            f'w-full p-4 rounded-[10px] border flex items-start gap-3 {self.classes}'
        ).style(f'background: {bg}; border-color: {border};')

        self._container.__enter__()

        with ui.column().classes('flex-1 gap-1'):
            if self.title:
                with ui.row().classes('items-center gap-2'):
                    ui.icon(icon, size='sm').style(f'color: {text};')
                    ui.label(self.title).classes(f'{Theme.TEXT_BODY_SM} font-extrabold').style(f'color: {text};')
            ui.label(self.message).classes(f'{Theme.TEXT_BODY_SM}').style(f'color: {text};')

        if self.dismissible:
            ui.button(icon='close', on_click=lambda: self.on_dismiss() if self.on_dismiss else None).props(
                'flat round dense size=sm'
            ).classes(f'text-[{text}] mt-0.5').style(f'color: {text};')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)
