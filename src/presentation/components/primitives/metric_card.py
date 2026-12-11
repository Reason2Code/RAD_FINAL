"""Metric/KPI card for dashboard views."""
from nicegui import ui
from ..theme import Theme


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
