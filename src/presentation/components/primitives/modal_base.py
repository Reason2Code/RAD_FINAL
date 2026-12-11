"""Base modal component with consistent styling."""
from collections.abc import Callable
from nicegui import ui
from ..theme import Theme


class ModalBase:
    """
    Base modal component with consistent styling.

    Matches figma modal specifications:
    - 520px max-width (default), 480px (small)
    - 5px top border in brand primary
    - 14px border radius
    - Shadow: 0 18px 44px rgba(15,23,42,0.24)
    """

    def __init__(
        self,
        title: str,
        subtitle: str = '',
        max_width: str = '520px',
        top_border_color: str = Theme.PRIMARY,
        on_close: Callable | None = None,
        classes: str = '',
    ):
        self.title = title
        self.subtitle = subtitle
        self.max_width = max_width
        self.top_border_color = top_border_color
        self.on_close = on_close
        self.classes = classes
        self._dialog: ui.dialog | None = None
        self._content_container: ui.element | None = None

    def __enter__(self):
        self._dialog = ui.dialog().classes(self.classes)
        self._dialog.__enter__()

        with ui.card().classes(f'w-full max-w-[{self.max_width}] bg-white rounded-[14px] shadow-[0_18px_44px_rgba(15,23,42,0.24)] overflow-hidden'):
            # Top border accent
            ui.element('div').classes('w-full h-[5px]').style(f'background: {self.top_border_color};')

            with ui.column().classes('w-full gap-0 p-5'):
                # Header
                with ui.row().classes('w-full items-start justify-between gap-3'):
                    with ui.column().classes('gap-1'):
                        ui.label(self.title).classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                        if self.subtitle:
                            ui.label(self.subtitle).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')

                    ui.button(icon='close', on_click=lambda: (self.on_close() if self.on_close else None, self._dialog.close() if self._dialog else None)).props(
                        'flat round dense'
                    ).classes(f'text-[{Theme.TEXT_MUTED}] hover:bg-[{Theme.MUTED_BG}] mt-1')

                # Content area
                self._content_container = ui.column().classes('w-full gap-4 mt-2')
                self._content_container.__enter__()

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._content_container:
            self._content_container.__exit__(exc_type, exc_val, exc_tb)
        if self._dialog:
            self._dialog.__exit__(exc_type, exc_val, exc_tb)

    def open(self):
        if self._dialog:
            self._dialog.open()

    def close(self):
        if self._dialog:
            self._dialog.close()

    @property
    def content(self) -> ui.element | None:
        return self._content_container
