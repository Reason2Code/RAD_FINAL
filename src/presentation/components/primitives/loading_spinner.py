"""Loading spinner with optional message and imperative overlay API."""
from nicegui import ui
from ..theme import Theme


class LoadingSpinner:
    """
    Loading spinner with optional message.

    Usage (context manager):
        LoadingSpinner(message='Loading...', size='lg')

    Usage (imperative overlay):
        spinner = LoadingSpinner()
        spinner.show('Creating account...')
        spinner.hide()
    """

    _SIZE_MAP = {'sm': '20px', 'md': '32px', 'lg': '48px'}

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
        self._overlay: ui.element | None = None
        self._overlay_label: ui.label | None = None

    def __enter__(self):
        spinner_size = self._SIZE_MAP.get(self.size, self._SIZE_MAP['md'])

        self._container = ui.column().classes(f'items-center justify-center gap-3 {self.classes}')
        self._container.__enter__()

        ui.spinner(size=spinner_size, color=Theme.PRIMARY)

        if self.message:
            ui.label(self.message).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)

    # --- imperative overlay API -------------------------------------------

    def _ensure_overlay(self) -> None:
        """Lazily build the fixed full-screen overlay."""
        if self._overlay is not None:
            return
        spinner_size = self._SIZE_MAP.get(self.size, self._SIZE_MAP['md'])
        self._overlay = ui.element('div').classes(
            'fixed inset-0 z-50 flex flex-col items-center justify-center gap-3 '
            'bg-black/30 backdrop-blur-sm'
        )
        with self._overlay:
            with ui.card().classes('items-center gap-3 px-8 py-6 rounded-xl shadow-lg border-0'):
                ui.spinner(size=spinner_size, color=Theme.PRIMARY)
                self._overlay_label = ui.label(self.message or 'Please wait...').classes(
                    f'{Theme.TEXT_BODY_SM} font-medium text-[{Theme.TEXT_SECONDARY}]'
                )
        self._overlay.set_visibility(False)

    def show(self, message: str | None = None) -> None:
        """Display the blocking overlay, optionally overriding the message."""
        try:
            self._ensure_overlay()
        except Exception:  # no client connected / element slot gone
            return
        if message and self._overlay_label is not None:
            self._overlay_label.set_text(message)
        if self._overlay is not None:
            self._overlay.set_visibility(True)

    def hide(self) -> None:
        """Hide the blocking overlay."""
        if self._overlay is not None:
            self._overlay.set_visibility(False)
