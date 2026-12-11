"""Stepper component for multi-step flows with panel management."""
from collections.abc import Callable
from contextlib import contextmanager
from nicegui import ui
from ..theme import Theme


class Stepper:
    """
    Step indicator component for multi-step flows with panel management.

    Usage:
        stepper = Stepper(steps=['Step 1', 'Step 2', 'Step 3'], current=1)
        with stepper:
            with stepper.panel(0):
                ui.label('Step 1 content')
            with stepper.panel(1):
                ui.label('Step 2 content')
    """

    def __init__(
        self,
        steps: list[str],
        current: int = 0,
        classes: str = '',
    ):
        self.steps = steps
        self._current = current
        self.classes = classes
        self._panels: list[ui.element] = []
        self._indicator: ui.element | None = None
        self._on_change: Callable[[int], None] | None = None
        self._mounted = False

    @property
    def current_step_index(self) -> int:
        return self._current

    @property
    def is_first_step(self) -> bool:
        return self._current == 0

    @property
    def is_last_step(self) -> bool:
        return self._current >= len(self.steps) - 1

    def next_step(self) -> None:
        if not self.is_last_step:
            self._current += 1
            self._sync()

    def prev_step(self) -> None:
        if not self.is_first_step:
            self._current -= 1
            self._sync()

    def go_to(self, index: int) -> None:
        self._current = max(0, min(index, len(self.steps) - 1))
        self._sync()

    def on_change(self, callback: Callable[[int], None]) -> None:
        """Register a callback fired after each step change."""
        self._on_change = callback

    def __enter__(self):
        self._indicator = ui.row().classes(
            f'w-full items-center justify-center gap-2 {self.classes}'
        )
        self._render_indicator()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._mounted = True
        self._sync()

    def _render_indicator(self) -> None:
        if self._indicator is None:
            return
        self._indicator.clear()
        with self._indicator:
            for i, step in enumerate(self.steps):
                is_active = i <= self._current
                is_current = i == self._current
                with ui.column().classes('items-center gap-1.5'):
                    circle_bg = Theme.PRIMARY if is_active else Theme.BORDER_LIGHT
                    circle_fg = '#ffffff' if is_active else Theme.TEXT_MUTED
                    circle = ui.element('div').classes(
                        f'w-8 h-8 rounded-full flex items-center justify-center '
                        f'{Theme.TEXT_BODY_SM} font-extrabold transition-all duration-300'
                    )
                    circle.style(f'background:{circle_bg}; color:{circle_fg};')
                    with circle:
                        if is_active and not is_current:
                            ui.icon('check', size='sm')
                        else:
                            ui.label(str(i + 1))

                    label_color = Theme.TEXT_PRIMARY if is_active else Theme.TEXT_MUTED
                    ui.label(step).classes(
                        f'{Theme.TEXT_CAPTION} font-extrabold text-center max-w-[80px]'
                    ).style(f'color:{label_color};')

                    if i < len(self.steps) - 1:
                        line_color = Theme.PRIMARY if is_active else Theme.BORDER_LIGHT
                        ui.element('div').classes('w-[60px] h-0.5').style(f'background:{line_color};')

    @contextmanager
    def panel(self, index: int):
        """Open a container element for the given step panel."""
        container = ui.column().classes('w-full')
        self._panels.append(container)
        with container:
            yield container

    def _sync(self) -> None:
        """Apply visibility of panels and refresh indicator."""
        for i, panel in enumerate(self._panels):
            panel.set_visibility(i == self._current)
        if self._mounted:
            self._render_indicator()
        if self._on_change:
            self._on_change(self._current)
