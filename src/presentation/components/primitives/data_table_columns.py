"""Predefined column configurations for UC14 data tables."""
from typing import ClassVar


class DataTableColumns:
    """
    Predefined column configurations for UC14 data tables.
    """

    BRAND_COLUMNS: ClassVar[list[dict]] = [
        {'name': 'brand', 'label': 'Brand', 'field': 'brand', 'align': 'left', 'sortable': True},
        {'name': 'category', 'label': 'Category', 'field': 'category', 'align': 'left', 'sortable': True},
        {'name': 'status', 'label': 'Status', 'field': 'status', 'align': 'left', 'sortable': True},
        {'name': 'items', 'label': 'Items', 'field': 'items', 'align': 'center', 'sortable': True},
        {'name': 'revenue', 'label': 'Revenue (30d)', 'field': 'revenue', 'align': 'right', 'sortable': True},
        {'name': 'actions', 'label': 'Actions', 'field': 'actions', 'align': 'center', 'sortable': False},
    ]

    MENU_ITEM_COLUMNS: ClassVar[list[dict]] = [
        {'name': 'item', 'label': 'Menu Item', 'field': 'item', 'align': 'left', 'sortable': True},
        {'name': 'category', 'label': 'Category', 'field': 'category', 'align': 'left', 'sortable': True},
        {'name': 'price', 'label': 'Price (VND)', 'field': 'price', 'align': 'right', 'sortable': True},
        {'name': 'status', 'label': 'Status', 'field': 'status', 'align': 'left', 'sortable': True},
        {'name': 'actions', 'label': 'Actions', 'field': 'actions', 'align': 'center', 'sortable': False},
    ]
