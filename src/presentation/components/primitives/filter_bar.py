"""Filter bar for data tables."""
from collections.abc import Callable
from nicegui import ui
from ..theme import Theme


class FilterBar:
    """
    Filter bar for data tables.

    Matches figma/screens/uc14-virtual-brands.html filter bar:
    - 64px height, bg #F0F3FF
    - Search input, select dropdowns, action buttons
    """

    def __init__(
        self,
        on_search: Callable | None = None,
        on_filter_change: Callable | None = None,
        on_add: Callable | None = None,
        search_placeholder: str = 'Search...',
        filters: list[dict] | None = None,
        classes: str = '',
    ):
        self.on_search = on_search
        self.on_filter_change = on_filter_change
        self.on_add = on_add
        self.search_placeholder = search_placeholder
        self.filters = filters or []
        self.classes = classes
        self._search_input: ui.input | None = None

    def __enter__(self):
        with ui.element('div').classes(
            f'w-full h-[64px] px-4 sm:px-5 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] {self.classes}'
        ).style('background: #F0F3FF;') as container:
            container.__enter__()

            with ui.row().classes('w-full items-center justify-between gap-3'):
                # Search input
                with ui.row().classes('flex-1 items-center gap-2 max-w-[400px]'):
                    ui.icon('search', size='sm').classes(f'text-[{Theme.TEXT_MUTED}]')
                    self._search_input = ui.input(placeholder=self.search_placeholder).props(
                        'dense outlined square'
                    ).classes(
                        f'flex-1 {Theme.INPUT_BASE} {Theme.INPUT_FOCUS} px-3 py-2 text-sm bg-white'
                    )
                    if self.on_search:
                        self._search_input.on('update:model-value', self.on_search)

                # Filter dropdowns
                with ui.row().classes('items-center gap-2'):
                    for filter_config in self.filters:
                        ui.select(
                            options=filter_config.get('options', []),
                            value=filter_config.get('value'),
                            label=filter_config.get('label'),
                        ).props('dense outlined square').classes(
                            f'w-[160px] {Theme.INPUT_BASE} {Theme.INPUT_FOCUS} px-3 py-2 text-sm bg-white'
                        ).on('update:model-value', lambda e, fc=filter_config: self.on_filter_change(fc['key'], e.value) if self.on_filter_change else None)

                # Action buttons
                with ui.row().classes('items-center gap-2'):
                    if self.on_add:
                        ui.button('Add', on_click=self.on_add, icon='add').classes(
                            Theme.get_button_classes('primary', 'md', False)
                        ).style('font-size: 12.5px; padding: 9px 14px;')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass

    @property
    def search_input(self) -> ui.input | None:
        return self._search_input
