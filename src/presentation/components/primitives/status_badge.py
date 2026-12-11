"""Status badge component with semantic variants."""
from typing import ClassVar
from nicegui import ui
from ..theme import Theme


class StatusBadge:
    """
    Status badge component with semantic variants.

    Matches figma/screens/uc14-virtual-brands.html status badges:
    - Active: green bg/text
    - Inactive: gray bg/text
    - Pending: amber bg/text
    - Draft: slate bg/text
    """

    VARIANTS: ClassVar[dict[str, tuple[str, str, str]]] = {
        'active': (Theme.SUCCESS_BG, Theme.SUCCESS_TEXT, Theme.SUCCESS_BORDER),
        'inactive': (Theme.MUTED_BG, Theme.TEXT_MUTED, Theme.BORDER_LIGHT),
        'pending': (Theme.WARNING_BG, Theme.WARNING_TEXT, Theme.WARNING_BORDER),
        'draft': (Theme.SUBTLE_BG, Theme.TEXT_SECONDARY, Theme.BORDER_LIGHT),
        'archived': (Theme.DANGER_BG, Theme.DANGER_TEXT, Theme.DANGER_BORDER),
    }

    def __init__(
        self,
        text: str,
        variant: str = 'inactive',
        size: str = 'md',
        dot: bool = False,
        classes: str = '',
    ):
        self.text = text
        self.variant = variant
        self.size = size
        self.dot = dot
        self.classes = classes

    def __enter__(self):
        bg, text, border = self.VARIANTS.get(self.variant, self.VARIANTS['inactive'])

        size_map = {
            'sm': 'px-2 py-0.5 text-xs',
            'md': 'px-2.5 py-1 text-xs',
            'lg': 'px-3 py-1.5 text-sm',
        }

        with ui.element('div').classes(
            f'inline-flex items-center gap-1.5 rounded-[999px] border font-extrabold {size_map.get(self.size, size_map["md"])} {self.classes}'
        ).style(f'background: {bg}; border-color: {border}; color: {text};') as badge:
            badge.__enter__()

            if self.dot:
                ui.element('div').classes('w-1.5 h-1.5 rounded-full').style(f'background: {text};')

            ui.label(self.text)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass
