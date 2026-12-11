"""Form wrapper with consistent spacing and submit handling."""
from collections.abc import Callable
from nicegui import ui
from ..theme import Theme


class Form:
    """
    Form wrapper with consistent spacing and submit handling.

    Usage:
        with Form(on_submit=handle_submit) as form:
            form.add_field(FormField(label='Email', ...))
            form.add_field(FormField(label='Password', ...))
            form.add_submit_button('Submit', classes='...')
    """

    def __init__(
        self,
        on_submit: Callable | None = None,
        classes: str = '',
        gap: str = 'gap-4',
    ):
        self.on_submit = on_submit
        self.classes = classes
        self.gap = gap
        self._container: ui.element | None = None
        self._fields: list = []

    def __enter__(self):
        self._container = ui.column().classes(f'w-full {self.gap} {self.classes}')
        self._container.__enter__()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)

    def add_field(self, field):
        """Add and render a form field inside the form."""
        self._fields.append(field)
        field.__enter__()
        return field

    def values(self) -> dict:
        """Collect current values from all rendered fields, keyed by label."""
        return {
            field.label: field.input.value
            for field in self._fields
            if field.input is not None
        }

    def submit(self) -> None:
        """Trigger the form submit handler with collected values."""
        if self.on_submit:
            self.on_submit(self.values())

    def add_submit_button(self, label: str, classes: str = '', on_click: Callable | None = None):
        """Add a submit button to the form."""
        handler = on_click
        if handler is None:
            handler = lambda: self.submit()
        btn = ui.button(label, on_click=handler).classes(f'{Theme.BUTTON_BASE} {classes}')
        return btn
