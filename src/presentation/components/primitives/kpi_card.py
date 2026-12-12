"""KPI card for dashboard metrics."""
from nicegui import ui
from ..theme import Theme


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
