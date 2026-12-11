"""FormField component with label, input, and error handling."""
from collections.abc import Callable
from nicegui import ui
from ..theme import Theme


class FormField:
    """
    Consistent form field wrapper with label, input, and error handling.

    Usage:
        FormField(
            label='Email',
            placeholder='Enter email',
            type='email',
            error='Invalid email format'
        )
    """

    def __init__(
        self,
        label: str,
        placeholder: str = '',
        type: str = 'text',
        value: str = '',
        error: str = '',
        required: bool = False,
        disabled: bool = False,
        size: str = 'md',
        classes: str = '',
        on_change: Callable | None = None,
        options: list | None = None,
    ):
        self.label = label
        self.placeholder = placeholder
        self.type = type
        self.value = value
        self.error = error
        self.required = required
        self.disabled = disabled
        self.size = size
        self.classes = classes
        self.on_change = on_change
        self.options = options
        self._input = None

    def __enter__(self):
        with ui.column().classes(f'w-full gap-1.5 {self.classes}'):
            label_text = f'{self.label} *' if self.required else self.label
            ui.label(label_text).classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}]')

            if self.type == 'select':
                self._input = ui.select(
                    options=self.options or [],
                    value=self.value or None,
                ).classes(Theme.get_input_classes(self.size)).props('outlined')
            elif self.type == 'textarea':
                self._input = ui.textarea(
                    placeholder=self.placeholder,
                    value=self.value,
                ).classes(Theme.get_input_classes(self.size)).props('outlined')
            else:
                self._input = ui.input(
                    placeholder=self.placeholder,
                    value=self.value,
                ).props(f'type={self.type}').classes(
                    Theme.get_input_classes(self.size)
                )

            if self.disabled:
                self._input.props('disabled')

            if self.on_change:
                self._input.on('update:model-value', self.on_change)

            if self.error:
                ui.label(self.error).classes(f'{Theme.TEXT_CAPTION} font-medium').style(f'color: {Theme.DANGER_TEXT};')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass

    @property
    def input(self) -> ui.input | None:
        return self._input
