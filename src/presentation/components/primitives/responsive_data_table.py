"""Responsive data table wrapper with horizontal scroll on mobile."""
from collections.abc import Callable
from nicegui import ui
from ..theme import Theme


class ResponsiveDataTable:
    """
    Responsive data table wrapper with horizontal scroll on mobile.

    Matches figma/screens/uc14-virtual-brands.html table:
    - Min-width 880px with horizontal scroll on mobile
    - Consistent header/cell styling
    """

    def __init__(
        self,
        columns: list[dict],
        rows: list[dict],
        row_key: str = 'id',
        selection: Callable | None = None,
        pagination: int = 10,
        min_width: str = '880px',
        classes: str = '',
    ):
        self.columns = columns
        self.rows = rows
        self.row_key = row_key
        self.selection = selection
        self.pagination = pagination
        self.min_width = min_width
        self.classes = classes
        self._table: ui.table | None = None
        self._scroll_container: ui.element | None = None

    def __enter__(self):
        # Scroll container for horizontal overflow on mobile
        self._scroll_container = ui.element('div').classes(
            f'w-full overflow-x-auto {self.classes}'
        ).style(f'min-width: {self.min_width};')
        self._scroll_container.__enter__()

        self._table = ui.table(
            columns=self.columns,
            rows=self.rows,
            row_key=self.row_key,
            selection=self.selection,
            pagination=self.pagination,
        ).classes('w-full')

        # Apply consistent styling
        self._table.style(f'''
            --q-table-header-bg: {Theme.SUBTLE_BG};
            --q-table-header-color: {Theme.TEXT_SECONDARY};
            --q-table-border-color: {Theme.BORDER_LIGHT};
            --q-table-row-hover-bg: {Theme.MUTED_BG};
        ''')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._scroll_container:
            self._scroll_container.__exit__(exc_type, exc_val, exc_tb)

    @property
    def table(self) -> ui.table | None:
        return self._table
