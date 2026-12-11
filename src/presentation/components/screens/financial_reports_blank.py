"""
Financial Reports Blank Screen (UC16)
=====================================

Matches figma/screens/financial-reports-blank.html:
- 1240px max-width desktop shell
- Header with title, subtitle, date range picker, export button
- KPI cards row (3 cards)
- Filter bar
- Empty state with illustration
- Report type tabs
"""

from collections.abc import Callable

from nicegui import ui

from ..theme import Theme
from ..uc14_components import FilterBar, KPICard


class FinancialReportsBlankScreen:
    """
    Financial Reports Blank Screen component.

    Usage:
        FinancialReportsBlankScreen(
            on_export=handle_export,
            on_date_change=handle_date_change,
            on_tab_change=handle_tab_change,
            kpi_data=[...],
            classes=''
        )
    """

    def __init__(
        self,
        on_export: Callable | None = None,
        on_date_change: Callable | None = None,
        on_tab_change: Callable | None = None,
        kpi_data: list | None = None,
        classes: str = '',
    ):
        self.on_export = on_export
        self.on_date_change = on_date_change
        self.on_tab_change = on_tab_change
        self.kpi_data = kpi_data or [
            {'label': 'Total Revenue', 'value': '₫ 1,245,800,000', 'change': '+12.5%', 'trend': 'up'},
            {'label': 'Total Orders', 'value': '8,432', 'change': '+8.2%', 'trend': 'up'},
            {'label': 'Avg Order Value', 'value': '₫ 147,700', 'change': '-2.1%', 'trend': 'down'},
        ]
        self.classes = classes
        self._container: ui.element | None = None

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        # Desktop shell - 1240px max-width
        with ui.column().classes('w-full max-w-[1240px] mx-auto p-4 sm:p-6 lg:p-8'):

            # Header
            with ui.row().classes('w-full items-start justify-between gap-4 mb-6'):
                with ui.column().classes('gap-1'):
                    ui.label('Financial Reports').classes(f'{Theme.TEXT_H3} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                    ui.label('Revenue, orders, and performance analytics').classes(f'{Theme.TEXT_BODY} text-[{Theme.TEXT_SECONDARY}]')

                with ui.row().classes('items-center gap-3'):
                    # Date range picker
                    with ui.element('div').classes('relative'):
                        ui.input(
                            placeholder='Date Range',
                            value='Jan 1 - Jan 31, 2025',
                            on_change=lambda e: self.on_date_change(e.value) if self.on_date_change else None
                        ).classes(
                            f'w-[280px] {Theme.get_input_classes()} pr-10'
                        ).props('dense outlined')
                        ui.icon('date_range', size='sm').classes('absolute right-3 top-1/2 -translate-y-1/2').style(f'color: {Theme.TEXT_MUTED};')

                    # Export button
                    ui.button(
                        'Export',
                        on_click=lambda: self.on_export() if self.on_export else None,
                        icon='download',
                    ).classes(f'{Theme.get_button_classes("outline", "md", True)}')

            # KPI Cards row
            with ui.row().classes('w-full gap-4 mb-6'):
                for kpi in self.kpi_data:
                    with KPICard(
                        label=kpi['label'],
                        value=kpi['value'],
                        subtext=kpi['change'],
                        top_color=Theme.SUCCESS if kpi['trend'] == 'up' else Theme.DANGER,
                    ):
                        pass

            # Filter bar
            FilterBar(
                search_placeholder='Search reports...',
                filters=[
                    {'label': 'Report Type', 'options': ['All', 'Revenue', 'Orders', 'Payouts', 'Refunds']},
                    {'label': 'Period', 'options': ['Today', 'This Week', 'This Month', 'Custom']},
                    {'label': 'Status', 'options': ['All', 'Generated', 'Pending', 'Failed']},
                ],
                on_search=lambda q: None,
                on_filter_change=lambda f: None,
            )

            # Report type tabs
            with ui.row().classes('w-full gap-1 mb-4'):
                tabs = ['Revenue Summary', 'Order Analytics', 'Payout Report', 'Refund Tracker']
                for i, tab in enumerate(tabs):
                    is_active = i == 0
                    ui.button(
                        tab,
                        on_click=lambda t=tab: self.on_tab_change(t) if self.on_tab_change else None,
                    ).classes(
                        f'flex-1 px-4 py-2.5 rounded-[8px] {Theme.TEXT_BODY_SM} font-extrabold '
                        f'{"bg-white text-[{Theme.PRIMARY}] shadow-sm" if is_active else "text-[{Theme.TEXT_MUTED}] hover:bg-[{Theme.MUTED_BG}]"}'
                    ).style(
                        'border: 1px solid ' + (Theme.BORDER_LIGHT if is_active else Theme.BORDER_MEDIUM) + ';'
                    )

            # Empty state
            with ui.column().classes('w-full items-center justify-center py-16 px-4'):
                # Illustration placeholder
                ui.element('div').classes('w-48 h-48 rounded-full flex items-center justify-center mb-6').style(
                    f'background: {Theme.PRIMARY_SOFT};'
                ).add(ui.icon('analytics', size='6xl').classes(f'text-[{Theme.PRIMARY}]'))

                ui.label('No Reports Generated Yet').classes(f'{Theme.TEXT_H4} font-extrabold text-[{Theme.TEXT_PRIMARY}] mb-2')
                ui.label(
                    'Generate your first financial report to see revenue trends, '
                    'order analytics, and payout summaries.'
                ).classes(f'{Theme.TEXT_BODY} text-[{Theme.TEXT_SECONDARY}] text-center max-w-md mb-6')

                ui.button(
                    'Generate Report',
                    icon='add',
                    on_click=lambda: None
                ).classes(f'{Theme.get_button_classes("primary", "md", True)}')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)
