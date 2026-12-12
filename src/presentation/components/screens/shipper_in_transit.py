"""
Shipper In Transit Screen (UC10)
================================

Matches figma/screens/uc10-in-transit.html:
- 430px max-width mobile shell
- Live map placeholder
- Order header with status
- Delivery progress steps
- Customer info with call/message
- Arrive at Destination button
"""

from collections.abc import Callable

from nicegui import ui

from ..base_components import Card
from ..theme import Theme
from ..uc14_components import StatusBadge


class ShipperInTransitScreen:
    """
    Shipper In Transit Screen component.

    Usage:
        ShipperInTransitScreen(
            on_arrive=handle_arrive,
            on_call=handle_call,
            on_message=handle_message,
            on_back=handle_back,
            order_data={...}
        )
    """

    def __init__(
        self,
        on_arrive: Callable | None = None,
        on_call: Callable | None = None,
        on_message: Callable | None = None,
        on_back: Callable | None = None,
        order_data: dict | None = None,
        classes: str = '',
    ):
        self.on_arrive = on_arrive
        self.on_call = on_call
        self.on_message = on_message
        self.on_back = on_back
        self.order_data = order_data or {}
        self.classes = classes
        self._container: ui.element | None = None

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        # Mobile shell - 430px max-width
        with ui.column().classes('w-full max-w-[430px] mx-auto my-4 sm:my-8'), \
             ui.element('div').classes(
                'w-full rounded-[18px] '
                'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] overflow-hidden'
            ) as shell:
                shell.__enter__()
                shell.style(f'background: {Theme.BACKGROUND};')

                # Header
                with ui.row().classes('w-full items-center justify-between px-4 py-3 border-b border-[#e2e6ee] bg-white'):
                    ui.button(icon='arrow_back', on_click=lambda: self.on_back() if self.on_back else None).props(
                        'flat round dense'
                    ).classes(f'text-[{Theme.TEXT_SECONDARY}] hover:bg-[{Theme.MUTED_BG}]')

                    with ui.column().classes('flex-1 items-center gap-0'):
                        ui.label('In Transit').classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                        ui.label('ORD-0001').classes(f'{Theme.TEXT_CAPTION} font-extrabold').style(f'color: {Theme.TEXT_MUTED};')

                    ui.html('''
                        <div style="
                            width: 32px;
                            height: 32px;
                            border-radius: 50%;
                            background: {Theme.INFO};
                            color: white;
                            display: flex;
                            align-items: center;
                            justify-content: center;
                        ">🛵</div>
                    ''')

                # Live map placeholder
                with ui.element('div').classes('w-full h-[200px] bg-[#e2e8f0] relative'):
                    ui.element('div').classes('absolute inset-0 flex items-center justify-center flex-col gap-2').style(f'color: {Theme.TEXT_MUTED};') \
                        .add(ui.icon('map', size='xl')) \
                        .add(ui.label('Live Map View').classes(f'{Theme.TEXT_H5} font-extrabold')) \
                        .add(ui.label('Shipper → Customer').classes(f'{Theme.TEXT_BODY_SM}'))

                    # ETA badge
                    ui.element('div').classes('absolute top-3 right-3 px-3 py-1.5 rounded-[999px] font-extrabold text-sm').style(
                        f'background: {Theme.INFO}; color: white;'
                    ).add(ui.label('ETA 12:25 PM'))

                # Order status bar
                with ui.element('div').classes('w-full px-4 py-3 bg-white border-b border-[#e2e6ee]'), \
                     ui.row().classes('w-full items-center justify-between'):
                    StatusBadge('IN TRANSIT', variant='info', size='md', dot=True)
                    ui.label('Deliver by 12:30 PM').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                # Content
                with ui.column().classes('w-full p-4 gap-4'):

                    # Progress steps
                    with Card(variant='default', padding=True) as card:
                        card.__enter__()
                        ui.label('Delivery Progress').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}] mb-4')

                        steps = [
                            {'label': 'Picked Up', 'time': '12:15 PM', 'completed': True, 'current': False},
                            {'label': 'In Transit', 'time': '12:20 PM', 'completed': True, 'current': True},
                            {'label': 'Arrived', 'time': '—', 'completed': False, 'current': False},
                            {'label': 'Delivered', 'time': '—', 'completed': False, 'current': False},
                        ]

                        for i, step in enumerate(steps):
                            with ui.row().classes('w-full items-start gap-3'):
                                # Step indicator
                                with ui.column().classes('items-center gap-0'):
                                    if step['completed']:
                                        ui.icon('check_circle', size='lg').classes(f'text-[{Theme.SUCCESS_TEXT}]')
                                    elif step['current']:
                                        ui.element('div').classes('w-6 h-6 rounded-full border-2').style(
                                            f'border-color: {Theme.PRIMARY}; background: white;'
                                        )
                                    else:
                                        ui.element('div').classes('w-6 h-6 rounded-full border-2').style(
                                            f'border-color: {Theme.BORDER_MEDIUM}; background: white;'
                                        )

                                    # Connector line
                                    if i < len(steps) - 1:
                                        line_color = Theme.SUCCESS_TEXT if step['completed'] else Theme.BORDER_MEDIUM
                                        ui.element('div').classes('w-0.5 h-12').style(f'background: {line_color};')

                                # Step content
                                with ui.column().classes('flex-1 gap-0.5 pt-1'):
                                    with ui.row().classes('items-center gap-2'):
                                        ui.label(step['label']).classes(
                                            f'{Theme.TEXT_BODY} font-extrabold '
                                            f'{"text-[{Theme.TEXT_PRIMARY}]" if step["completed"] or step["current"] else "text-[{Theme.TEXT_MUTED]}"}'
                                        )
                                        if step['current']:
                                            ui.html(f'''
                                                <span style="
                                                    display: inline-flex;
                                                    align-items: center;
                                                    padding: 1px 6px;
                                                    background: {Theme.PRIMARY_SOFT};
                                                    border: 1px solid {Theme.PRIMARY_BORDER};
                                                    border-radius: 999px;
                                                    color: {Theme.PRIMARY};
                                                    font-size: 10px;
                                                    font-weight: 700;
                                                ">CURRENT</span>
                                            ''')

                                    ui.label(step['time']).classes(
                                        f'{Theme.TEXT_CAPTION} '
                                        f'{"text-[{Theme.TEXT_SECONDARY}]" if step["completed"] else "text-[{Theme.TEXT_MUTED]}"}'
                                    )

                    # Customer info
                    with Card(variant='default', padding=True) as card:
                        card.__enter__()
                        with ui.column().classes('w-full gap-3'):
                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label('Customer').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                StatusBadge('PENDING', variant='warning', size='sm')

                            with ui.row().classes('items-center gap-3'):
                                ui.element('div').classes('w-12 h-12 rounded-full').style(f'background: {Theme.PRIMARY_SOFT};')
                                with ui.column().classes('gap-0.5'):
                                    ui.label(self.order_data.get('customer_name', 'Nguyen Van A')).classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                    ui.label(self.order_data.get('customer_address', '456 Le Loi, D1')).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')

                            # Contact buttons
                            with ui.row().classes('w-full gap-2'):
                                ui.button(
                                    'Call',
                                    on_click=lambda: self.on_call() if self.on_call else None,
                                    icon='call'
                                ).classes(
                                    f'flex-1 {Theme.get_button_classes("outline", "md", True)}'
                                ).style('font-size: 12.5px;')

                                ui.button(
                                    'Message',
                                    on_click=lambda: self.on_message() if self.on_message else None,
                                    icon='chat'
                                ).classes(
                                    f'flex-1 {Theme.get_button_classes("outline", "md", True)}'
                                ).style('font-size: 12.5px;')

                    # Arrive button
                    ui.button(
                        'Arrive at Destination',
                        on_click=lambda: self.on_arrive() if self.on_arrive else None,
                        icon='location_on'
                    ).classes(
                        f'w-full {Theme.get_button_classes("primary", "md", True)} py-3 text-sm'
                    ).style('font-size: 13px; padding-top: 12px; padding-bottom: 12px;')

                shell.__exit__(None, None, None)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)