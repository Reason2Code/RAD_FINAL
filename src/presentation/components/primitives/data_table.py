"""DataTable component with consistent styling."""
from collections.abc import Callable
from nicegui import ui
from ..theme import Theme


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
