"""
UC14 Virtual Brand Management Components
=========================================

Specialized components for the Virtual Brand Management use case (UC14).
These components implement the exact design specifications from Figma screens.
"""

from collections.abc import Callable

from nicegui import ui

from .theme import Theme


class MetricCard:
    """
    Metric/KPI card for dashboard views.

    Matches figma/screens/uc14-virtual-brands.html metric cards:
    - 3-column grid on desktop, 2-col at 900px, 1-col at 560px
    - 122px height, colored top border (3px)
    - Label, value, trend indicator
    """

    def __init__(
        self,
        label: str,
        value: str,
        trend: str = '',
        trend_positive: bool = True,
        top_color: str = Theme.PRIMARY,
        icon: str = '',
        classes: str = '',
    ):
        self.label = label
        self.value = value
        self.trend = trend
        self.trend_positive = trend_positive
        self.top_color = top_color
        self.icon = icon
        self.classes = classes
        self._container: ui.element | None = None

    def __enter__(self):
        self._container = ui.element('div').classes(
            f'flex-1 min-w-[240px] p-4 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white {self.classes}'
        )
        self._container.__enter__()
        self._container.style(f'border-top: 3px solid {self.top_color}; box-shadow: {Theme.SHADOW_CARD};')

        with ui.column().classes('w-full gap-2'):
            with ui.row().classes('w-full items-center justify-between'):
                ui.label(self.label).classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider text-[{Theme.TEXT_MUTED}]')
                if self.icon:
                    ui.icon(self.icon, size='lg').style(f'color: {self.top_color};')

            ui.label(self.value).classes(f'{Theme.TEXT_MONO} text-2xl font-extrabold text-[{Theme.TEXT_PRIMARY}]')

            if self.trend:
                trend_color = Theme.SUCCESS_TEXT if self.trend_positive else Theme.DANGER_TEXT
                trend_icon = 'trending_up' if self.trend_positive else 'trending_down'
                with ui.row().classes('items-center gap-1'):
                    ui.icon(trend_icon, size='xs').style(f'color: {trend_color};')
                    ui.label(self.trend).classes(f'{Theme.TEXT_CAPTION} font-extrabold').style(f'color: {trend_color};')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)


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


class StatusBadge:
    """
    Status badge component with semantic variants.

    Matches figma/screens/uc14-virtual-brands.html status badges:
    - Active: green bg/text
    - Inactive: gray bg/text
    - Pending: amber bg/text
    - Draft: slate bg/text
    """

    from typing import ClassVar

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


class KPICard:
    """
    KPI card for dashboard metrics.

    Matches figma/screens/uc14-virtual-brands.html KPI cards:
    - 3-col grid, 122px height
    - Colored top border (3px)
    - Label, value, subtext
    """

    def __init__(
        self,
        label: str,
        value: str,
        subtext: str = '',
        top_color: str = Theme.PRIMARY,
        badge_text: str = '',
        badge_variant: str = 'neutral',
        classes: str = '',
    ):
        self.label = label
        self.value = value
        self.subtext = subtext
        self.top_color = top_color
        self.badge_text = badge_text
        self.badge_variant = badge_variant
        self.classes = classes
        self._container: ui.element | None = None

    def __enter__(self):
        badge_color_map = {
            'primary': (Theme.PRIMARY_SOFT, Theme.PRIMARY),
            'success': (Theme.SUCCESS_BG, Theme.SUCCESS_TEXT),
            'warning': (Theme.WARNING_BG, Theme.WARNING_TEXT),
            'danger': (Theme.DANGER_BG, Theme.DANGER_TEXT),
            'neutral': (Theme.MUTED_BG, Theme.TEXT_SECONDARY),
        }
        badge_bg, badge_text = badge_color_map.get(self.badge_variant, badge_color_map['neutral'])

        self._container = ui.element('div').classes(
            f'flex-1 min-w-[240px] p-4 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white {self.classes}'
        )
        self._container.__enter__()
        self._container.style(f'border-top: 3px solid {self.top_color}; box-shadow: {Theme.SHADOW_CARD};')

        with ui.column().classes('w-full gap-2'):
            with ui.row().classes('w-full items-center justify-between'):
                ui.label(self.label).classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider text-[{Theme.TEXT_MUTED}]')
                if self.badge_text:
                    ui.html(f'''
                        <span style="
                            display: inline-flex;
                            align-items: center;
                            padding: 2px 6px;
                            background: {badge_bg};
                            border: 1px solid {badge_bg};
                            border-radius: 999px;
                            color: {badge_text};
                            font-size: 10px;
                            font-weight: 700;
                        ">{self.badge_text}</span>
                    ''')

            ui.label(self.value).classes(f'{Theme.TEXT_MONO} text-2xl font-extrabold text-[{Theme.TEXT_PRIMARY}]')

            if self.subtext:
                ui.label(self.subtext).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)


class DataTableColumns:
    """
    Predefined column configurations for UC14 data tables.
    """

    from typing import ClassVar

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