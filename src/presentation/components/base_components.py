"""
Base UI Components
==================

Fundamental building blocks used across all use cases.
These components are use-case agnostic and provide the foundation
for more specialized components.
"""

from collections.abc import Callable

from nicegui import ui

from .theme import Theme


class Card:
    """
    Base card component with consistent styling.

    Usage:
        with Card() as card:
            ui.label('Content')
    """

    def __init__(
        self,
        variant: str = 'default',
        classes: str = '',
        padding: bool = True,
    ):
        self.variant = variant
        self.classes = classes
        self.padding = padding
        self._container: ui.element | None = None

    def __enter__(self):
        card_classes = Theme.get_card_classes(self.variant)
        if self.padding:
            card_classes += f' {Theme.CARD_PADDING}'
        if self.classes:
            card_classes += f' {self.classes}'

        self._container = ui.element('div').classes(card_classes)
        self._container.__enter__()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)

    def style(self, style_str: str):
        """Apply inline styles to the card container."""
        if self._container:
            self._container.style(style_str)
        return self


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
        self._input: ui.input | None = None

    def __enter__(self):
        with ui.column().classes(f'w-full gap-1.5 {self.classes}'):
            label_text = f'{self.label} *' if self.required else self.label
            ui.label(label_text).classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}]')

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


class Form:
    """
    Form wrapper with consistent spacing and submit handling.

    Usage:
        with Form(on_submit=handle_submit) as form:
            FormField(label='Email', ...)
            FormField(label='Password', ...)
            ui.button('Submit', type='submit').classes(...)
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

    def __enter__(self):
        self._container = ui.column().classes(f'w-full {self.gap} {self.classes}')
        self._container.__enter__()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)


class Stepper:
    """
    Step indicator component for multi-step flows.

    Usage:
        Stepper(steps=['Step 1', 'Step 2', 'Step 3'], current=1)
    """

    def __init__(
        self,
        steps: list[str],
        current: int = 0,
        classes: str = '',
    ):
        self.steps = steps
        self.current = current
        self.classes = classes

    def __enter__(self):
        with ui.row().classes(f'w-full items-center justify-center gap-2 {self.classes}'):
            for i, step in enumerate(self.steps):
                is_active = i <= self.current
                is_current = i == self.current

                with ui.column().classes('items-center gap-1.5'):
                    # Step circle
                    circle_classes = (
                        f'w-8 h-8 rounded-full flex items-center justify-center '
                        f'{Theme.TEXT_BODY_SM} font-extrabold transition-all duration-300 '
                        f'{"bg-[{Theme.PRIMARY}] text-white" if is_active else "bg-[{Theme.BORDER_LIGHT}] text-[{Theme.TEXT_MUTED]}"}'
                    )
                    with ui.element('div').classes(circle_classes):
                        if is_active and not is_current:
                            ui.icon('check', size='sm')
                        else:
                            ui.label(str(i + 1))

                    # Step label
                    label_classes = (
                        f'{Theme.TEXT_CAPTION} font-extrabold text-center max-w-[80px] '
                        f'{"text-[{Theme.TEXT_PRIMARY}]" if is_active else "text-[{Theme.TEXT_MUTED]}"}'
                    )
                    ui.label(step).classes(label_classes)

                    # Connector line (except last)
                    if i < len(self.steps) - 1:
                        line_color = Theme.PRIMARY if is_active else Theme.BORDER_LIGHT
                        ui.element('div').classes('w-[60px] h-0.5').style(f'background: {line_color};')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass


class DataTable:
    """
    Base data table component with consistent styling.

    Usage:
        DataTable(
            columns=[{'name': 'id', 'label': 'ID', 'field': 'id'}],
            rows=[{'id': 1, 'name': 'Item 1'}],
            row_key='id'
        )
    """

    def __init__(
        self,
        columns: list[dict],
        rows: list[dict],
        row_key: str = 'id',
        selection: Callable | None = None,
        pagination: int = 10,
        classes: str = '',
    ):
        self.columns = columns
        self.rows = rows
        self.row_key = row_key
        self.selection = selection
        self.pagination = pagination
        self.classes = classes
        self._table: ui.table | None = None

    def __enter__(self):
        self._table = ui.table(
            columns=self.columns,
            rows=self.rows,
            row_key=self.row_key,
            selection=self.selection,
            pagination=self.pagination,
        ).classes(f'w-full {self.classes}')

        # Apply consistent styling
        self._table.style('''
            --q-table-header-bg: #f8f9fb;
            --q-table-header-color: #4b5565;
            --q-table-border-color: #e2e6ee;
        ''')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass

    @property
    def table(self) -> ui.table | None:
        return self._table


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


class LoadingSpinner:
    """
    Loading spinner with optional message.

    Usage:
        LoadingSpinner(message='Loading...', size='lg')
    """

    def __init__(
        self,
        message: str = '',
        size: str = 'md',
        classes: str = '',
    ):
        self.message = message
        self.size = size
        self.classes = classes
        self._container: ui.element | None = None

    def __enter__(self):
        size_map = {
            'sm': '20px',
            'md': '32px',
            'lg': '48px',
        }
        spinner_size = size_map.get(self.size, size_map['md'])

        self._container = ui.column().classes(f'items-center justify-center gap-3 {self.classes}')
        self._container.__enter__()

        ui.spinner(size=spinner_size, color=Theme.PRIMARY)

        if self.message:
            ui.label(self.message).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)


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


class DecorativeBackdrop:
    """
    Decorative background elements for visual interest.

    Usage:
        DecorativeBackdrop(variant='hero')
    """

    def __init__(
        self,
        variant: str = 'hero',
        classes: str = '',
    ):
        self.variant = variant
        self.classes = classes

    def __enter__(self):
        if self.variant == 'hero':
            # Hero gradient backdrop
            ui.element('div').classes(
                f'fixed inset-0 -z-10 {self.classes}'
            ).style(f'background: {Theme.GRADIENT_HERO};')

            # Decorative circles
            ui.element('div').classes('fixed top-20 right-10 -z-10').style('''
                width: 300px;
                height: 300px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(184, 68, 5, 0.15) 0%, transparent 70%);
            ''')
            ui.element('div').classes('fixed bottom-20 left-10 -z-10').style('''
                width: 200px;
                height: 200px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(12, 88, 156, 0.15) 0%, transparent 70%);
            ''')

        elif self.variant == 'registration':
            # Registration page backdrop
            ui.element('div').classes(
                f'fixed inset-0 -z-10 {self.classes}'
            ).style(f'background: {Theme.GRADIENT_HERO};')

            ui.element('div').classes('fixed top-1/4 right-0 -z-10').style('''
                width: 400px;
                height: 400px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(184, 68, 5, 0.12) 0%, transparent 70%);
                transform: translate(30%, -20%);
            ''')
            ui.element('div').classes('fixed bottom-1/4 left-0 -z-10').style('''
                width: 300px;
                height: 300px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(12, 88, 156, 0.12) 0%, transparent 70%);
                transform: translate(-30%, 20%);
            ''')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass