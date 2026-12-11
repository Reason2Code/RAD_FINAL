"""Card component with consistent styling."""
from nicegui import ui
from ..theme import Theme


class Card:
    """
    Base card component with consistent styling.

    Usage:
        with Card(title='Title', description='Description') as card:
            ui.label('Content')
    """

    def __init__(
        self,
        title: str = '',
        description: str = '',
        variant: str = 'default',
        classes: str = '',
        padding: bool = True,
    ):
        self.title = title
        self.description = description
        self.variant = variant
        self.classes = classes
        self.padding = padding
        self._container: ui.element | None = None
        self._header_container: ui.element | None = None

    def __enter__(self):
        card_classes = Theme.get_card_classes(self.variant)
        if self.padding:
            card_classes += f' {Theme.CARD_PADDING}'
        if self.classes:
            card_classes += f' {self.classes}'

        self._container = ui.element('div').classes(card_classes)
        self._container.__enter__()

        # Add header if title or description provided
        if self.title or self.description:
            self._header_container = ui.column().classes('w-full gap-1 mb-4')
            self._header_container.__enter__()
            if self.title:
                ui.label(self.title).classes(f'{Theme.TEXT_H4} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
            if self.description:
                ui.label(self.description).classes(f'{Theme.TEXT_BODY} text-[{Theme.TEXT_SECONDARY}]')
            self._header_container.__exit__(None, None, None)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)

    def style(self, style_str: str):
        """Apply inline styles to the card container."""
        if self._container:
            self._container.style(style_str)
        return self
