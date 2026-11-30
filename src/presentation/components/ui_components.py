"""Reusable UI components for SaigonBite (author: 524H0003)."""
from __future__ import annotations

from nicegui import ui
from typing import Callable, Optional, Any
from dataclasses import dataclass


@dataclass
class FormField:
    """Configuration for a form field."""
    name: str
    label: str
    field_type: str = 'text'  # text, password, email, number, select, textarea
    required: bool = False
    placeholder: str = ''
    options: dict = None
    value: Any = None  # Initial value for select, etc.
    validation: Callable[[str], bool] = None
    error_message: str = ''


class Card:
    """Styled card component."""

    def __init__(self, title: str = '', subtitle: str = '', classes: str = 'w-full p-6'):
        self.title = title
        self.subtitle = subtitle
        self.classes = classes
        self._card: Optional[ui.element] = None
        self._content_container: Optional[ui.element] = None

    def __enter__(self):
        self._card = ui.card().classes(self.classes)
        self._card.__enter__()
        if self.title:
            with ui.row().classes('w-full items-center justify-between mb-4'):
                ui.label(self.title).classes('text-h6')
                if self.subtitle:
                    ui.label(self.subtitle).classes('text-body2 text-gray-500')
        self._content_container = ui.column().classes('w-full gap-4')
        self._content_container.__enter__()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._content_container:
            self._content_container.__exit__(exc_type, exc_val, exc_tb)
        if self._card:
            self._card.__exit__(exc_type, exc_val, exc_tb)

    @property
    def content(self) -> ui.element:
        return self._content_container


class Form:
    """Form builder with validation."""

    def __init__(self, on_submit: Callable = None, classes: str = 'w-full gap-4'):
        self.on_submit = on_submit
        self.classes = classes
        self._fields: dict[str, ui.element] = {}
        self._field_configs: dict[str, FormField] = {}
        self._form_container: Optional[ui.element] = None
        self._submit_btn: Optional[ui.element] = None

    def __enter__(self):
        self._form_container = ui.column().classes(self.classes)
        self._form_container.__enter__()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._form_container:
            self._form_container.__exit__(exc_type, exc_val, exc_tb)

    def add_field(self, config: FormField) -> ui.element:
        """Add a form field based on configuration."""
        if config.field_type == 'text':
            field = ui.input(config.label, placeholder=config.placeholder).classes('w-full')
        elif config.field_type == 'password':
            field = ui.input(config.label, placeholder=config.placeholder, password=True).classes('w-full')
        elif config.field_type == 'email':
            field = ui.input(config.label, placeholder=config.placeholder).classes('w-full')
            field.props('type=email')
        elif config.field_type == 'number':
            field = ui.number(config.label, placeholder=config.placeholder).classes('w-full')
        elif config.field_type == 'select':
            field = ui.select(config.options or {}, label=config.label, value=config.value).classes('w-full')
        elif config.field_type == 'textarea':
            field = ui.textarea(config.label, placeholder=config.placeholder).classes('w-full')
        else:
            field = ui.input(config.label, placeholder=config.placeholder).classes('w-full')

        if config.required:
            field.props('required')
            # Add required indicator to label
            field.classes('required')

        self._fields[config.name] = field
        self._field_configs[config.name] = config
        return field

    def get_value(self, name: str) -> Any:
        """Get field value."""
        field = self._fields.get(name)
        return field.value if field else None

    def get_all_values(self) -> dict:
        """Get all field values."""
        return {name: field.value for name, field in self._fields.items()}

    def validate(self) -> tuple[bool, dict[str, str]]:
        """Validate all fields. Returns (is_valid, errors_dict)."""
        errors = {}
        for name, config in self._field_configs.items():
            value = self.get_value(name)
            if config.required and (value is None or str(value).strip() == ''):
                errors[name] = config.error_message or f'{config.label} is required'
            elif config.validation and value is not None:
                if not config.validation(str(value)):
                    errors[name] = config.error_message or f'Invalid {config.label.lower()}'
        return len(errors) == 0, errors

    def show_errors(self, errors: dict[str, str]) -> None:
        """Show validation errors on fields."""
        for name, error in errors.items():
            field = self._fields.get(name)
            if field:
                field.props(f'error-message="{error}"')
                field.classes('border-red-500')

    def clear_errors(self) -> None:
        """Clear all field errors."""
        for field in self._fields.values():
            field.props('error-message=""')
            field.classes(remove='border-red-500')

    def add_submit_button(self, label: str = 'Submit', classes: str = 'w-full mt-4 bg-primary text-white') -> ui.element:
        """Add a submit button."""
        def handle_submit():
            self.clear_errors()
            is_valid, errors = self.validate()
            if not is_valid:
                self.show_errors(errors)
                return
            if self.on_submit:
                self.on_submit(self.get_all_values())

        self._submit_btn = ui.button(label, on_click=handle_submit).classes(classes)
        return self._submit_btn

    def set_loading(self, loading: bool) -> None:
        """Set loading state on submit button."""
        if self._submit_btn:
            self._submit_btn.props(f'loading={str(loading).lower()}')


class Stepper:
    """Multi-step wizard component."""

    def __init__(self, steps: list[str], classes: str = 'w-full'):
        self.steps = steps
        self.classes = classes
        self._current_step = 0
        self._step_panels: list[ui.element] = []
        self._stepper_element: Optional[ui.element] = None
        self._on_step_change: Optional[Callable[[int], None]] = None

    def __enter__(self):
        with ui.column().classes(self.classes) as container:
            # Step indicator
            with ui.row().classes('w-full justify-center gap-2 mb-6') as indicator:
                for i, step in enumerate(self.steps):
                    with ui.column().classes('items-center') as step_col:
                        circle = ui.label(str(i + 1)).classes(
                            f'w-8 h-8 rounded-full flex items-center justify-center text-sm font-medium '
                            f'{"bg-primary text-white" if i == self._current_step else "bg-gray-200 text-gray-500"}'
                        )
                        ui.label(step).classes('text-xs text-center mt-1 text-gray-600')
                        if i < len(self.steps) - 1:
                            ui.icon('chevron_right').classes('text-gray-300 -mt-4')
            self._step_indicator = indicator

            # Step panels container
            self._panels_container = ui.column().classes('w-full')
            self._panels_container.__enter__()

            for i in range(len(self.steps)):
                panel = ui.column().classes('w-full gap-4')
                panel.visible = (i == self._current_step)
                self._step_panels.append(panel)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if hasattr(self, '_panels_container'):
            self._panels_container.__exit__(exc_type, exc_val, exc_tb)

    def get_panel(self, index: int) -> ui.element:
        """Get a step panel by index."""
        if 0 <= index < len(self._step_panels):
            return self._step_panels[index]
        return None

    def current_panel(self) -> ui.element:
        """Get the current step panel."""
        return self.get_panel(self._current_step)

    def next_step(self) -> bool:
        """Go to next step. Returns True if successful."""
        if self._current_step < len(self.steps) - 1:
            self._step_panels[self._current_step].visible = False
            self._current_step += 1
            self._step_panels[self._current_step].visible = True
            self._update_indicator()
            if self._on_step_change:
                self._on_step_change(self._current_step)
            return True
        return False

    def prev_step(self) -> bool:
        """Go to previous step. Returns True if successful."""
        if self._current_step > 0:
            self._step_panels[self._current_step].visible = False
            self._current_step -= 1
            self._step_panels[self._current_step].visible = True
            self._update_indicator()
            if self._on_step_change:
                self._on_step_change(self._current_step)
            return True
        return False

    def go_to_step(self, index: int) -> bool:
        """Go to a specific step."""
        if 0 <= index < len(self.steps):
            self._step_panels[self._current_step].visible = False
            self._current_step = index
            self._step_panels[self._current_step].visible = True
            self._update_indicator()
            if self._on_step_change:
                self._on_step_change(self._current_step)
            return True
        return False

    def on_step_change(self, handler: Callable[[int], None]) -> None:
        """Set step change handler."""
        self._on_step_change = handler

    def _update_indicator(self) -> None:
        """Update step indicator visual state."""
        # This would need to be implemented with actual element references
        pass

    @property
    def current_step_index(self) -> int:
        return self._current_step

    @property
    def is_last_step(self) -> bool:
        return self._current_step == len(self.steps) - 1

    @property
    def is_first_step(self) -> bool:
        return self._current_step == 0


class DataTable:
    """Enhanced data table component."""

    def __init__(self, columns: list[dict], rows: list[dict] = None, classes: str = 'w-full'):
        self.columns = columns
        self.rows = rows or []
        self.classes = classes
        self._table: Optional[ui.element] = None

    def build(self) -> ui.element:
        """Build the table."""
        self._table = ui.table(
            columns=self.columns,
            rows=self.rows,
            row_key='id' if any(c['name'] == 'id' for c in self.columns) else None
        ).classes(self.classes)
        return self._table

    def update_rows(self, rows: list[dict]) -> None:
        """Update table rows."""
        self.rows = rows
        if self._table:
            self._table.rows = rows
            self._table.update()

    def add_row(self, row: dict) -> None:
        """Add a row."""
        self.rows.append(row)
        if self._table:
            self._table.rows = self.rows
            self._table.update()

    def remove_row(self, key: Any) -> None:
        """Remove a row by key."""
        self.rows = [r for r in self.rows if r.get('id') != key]
        if self._table:
            self._table.rows = self.rows
            self._table.update()


class Alert:
    """Alert/notification banner component."""

    @staticmethod
    def success(message: str, dismissible: bool = True) -> ui.element:
        with ui.row().classes('w-full p-4 bg-green-50 border border-green-200 rounded-lg gap-3') as alert:
            ui.icon('check_circle').classes('text-green-600 text-xl')
            ui.label(message).classes('text-green-800 flex-1')
            if dismissible:
                ui.button(icon='close', on_click=lambda: alert.delete()).props('flat dense').classes('text-green-600')
        return alert

    @staticmethod
    def error(message: str, dismissible: bool = True) -> ui.element:
        with ui.row().classes('w-full p-4 bg-red-50 border border-red-200 rounded-lg gap-3') as alert:
            ui.icon('error').classes('text-red-600 text-xl')
            ui.label(message).classes('text-red-800 flex-1')
            if dismissible:
                ui.button(icon='close', on_click=lambda: alert.delete()).props('flat dense').classes('text-red-600')
        return alert

    @staticmethod
    def warning(message: str, dismissible: bool = True) -> ui.element:
        with ui.row().classes('w-full p-4 bg-yellow-50 border border-yellow-200 rounded-lg gap-3') as alert:
            ui.icon('warning').classes('text-yellow-600 text-xl')
            ui.label(message).classes('text-yellow-800 flex-1')
            if dismissible:
                ui.button(icon='close', on_click=lambda: alert.delete()).props('flat dense').classes('text-yellow-600')
        return alert

    @staticmethod
    def info(message: str, dismissible: bool = True) -> ui.element:
        with ui.row().classes('w-full p-4 bg-blue-50 border border-blue-200 rounded-lg gap-3') as alert:
            ui.icon('info').classes('text-blue-600 text-xl')
            ui.label(message).classes('text-blue-800 flex-1')
            if dismissible:
                ui.button(icon='close', on_click=lambda: alert.delete()).props('flat dense').classes('text-blue-600')
        return alert


class LoadingSpinner:
    """Loading spinner overlay."""

    def __init__(self, message: str = 'Loading...'):
        self.message = message
        self._overlay: Optional[ui.element] = None

    def show(self, message: str = None) -> None:
        """Show the loading spinner."""
        msg = message or self.message
        self._overlay = ui.dialog()
        with self._overlay, ui.card().classes('items-center gap-4 p-6'):
            ui.spinner(size='lg')
            ui.label(msg).classes('text-gray-600')
        self._overlay.open()

    def hide(self) -> None:
        """Hide the loading spinner."""
        if self._overlay:
            self._overlay.close()
            self._overlay = None


class ConfirmDialog:
    """Confirmation dialog."""

    def __init__(self, title: str, message: str, on_confirm: Callable, on_cancel: Callable = None):
        self.title = title
        self.message = message
        self.on_confirm = on_confirm
        self.on_cancel = on_cancel
        self._dialog: Optional[ui.element] = None

    def show(self) -> None:
        """Show the confirmation dialog."""
        self._dialog = ui.dialog()
        with self._dialog, ui.card().classes('p-6 gap-4'):
            ui.label(self.title).classes('text-h6')
            ui.label(self.message).classes('text-body1 text-gray-600')
            with ui.row().classes('w-full justify-end gap-2'):
                ui.button('Cancel', on_click=self._handle_cancel).props('flat').classes('text-gray-600')
                ui.button('Confirm', on_click=self._handle_confirm).classes('bg-red-600 text-white')
        self._dialog.open()

    def _handle_confirm(self) -> None:
        if self.on_confirm:
            self.on_confirm()
        if self._dialog:
            self._dialog.close()

    def _handle_cancel(self) -> None:
        if self.on_cancel:
            self.on_cancel()
        if self._dialog:
            self._dialog.close()