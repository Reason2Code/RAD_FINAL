"""
Shipper Shift Cash Ledger Screen (UC10)
=======================================

Matches figma/screens/uc10-shift-cash-ledger.html:
- 430px max-width mobile shell
- Ledger header with back button, title, avatar
- Shift subbar with shift ID and status badge
- Unremitted COD card with big VND amount, progress bar, cap pills
- Today's Collections section
- Shift Cash Settlement with deposit input
- Hub cashier drop info
- Reconcile Shift Cash button
"""

from collections.abc import Callable

from nicegui import ui

from ..base_components import Card
from ..theme import Theme


class ShipperShiftCashLedgerScreen:
    """
    Shipper Shift Cash Ledger Screen component.

    Usage:
        ShipperShiftCashLedgerScreen(
            on_reconcile=handle_reconcile,
            on_back=handle_back
        )
    """

    def __init__(
        self,
        on_reconcile: Callable | None = None,
        on_back: Callable | None = None,
        classes: str = '',
    ):
        self.on_reconcile = on_reconcile
        self.on_back = on_back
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

                # Ledger header
                with ui.row().classes('w-full items-center justify-between px-4 py-3 border-b border-[#e2e6ee] bg-white'):
                    with ui.row().classes('items-center gap-3'):
                        ui.button(icon='arrow_back', on_click=lambda: self.on_back() if self.on_back else None).props(
                            'flat round dense'
                        ).classes(f'text-[{Theme.TEXT_SECONDARY}] hover:bg-[{Theme.MUTED_BG}]')
                        with ui.column().classes('gap-0'):
                            ui.label('Shift Cash Ledger — SHP-001').classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                            ui.label('● END-OF-SHIFT SETTLEMENT').classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider').style(f'color: {Theme.SUCCESS_TEXT};')
                    ui.html('''
                        <div style="
                            width: 32px;
                            height: 32px;
                            border-radius: 50%;
                            background: {Theme.PRIMARY};
                            color: white;
                            display: flex;
                            align-items: center;
                            justify-content: center;
                        ">👤</div>
                    ''')

                # Shift subbar
                with ui.row().classes('w-full items-center justify-between px-4 py-2 border-b border-[#e2e6ee] bg-white'):
                    ui.label('SHP-001 • COD Ledger').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                    ui.html(f'''
                        <span style="
                            display: inline-flex;
                            align-items: center;
                            gap: 4px;
                            padding: 2px 8px;
                            background: {Theme.SUCCESS_BG};
                            border: 1px solid {Theme.SUCCESS_BORDER};
                            border-radius: 999px;
                            color: {Theme.SUCCESS_TEXT};
                            font-size: 10px;
                            font-weight: 700;
                        ">
                            <span style="
                                width: 6px;
                                height: 6px;
                                border-radius: 50%;
                                background: {Theme.SUCCESS_TEXT};
                            "></span>
                            SHIFT ACTIVE
                        </span>
                    ''')

                # Ledger body
                with ui.column().classes('w-full p-4 gap-4'):

                    # Unremitted COD card
                    with ui.element('div').classes(
                        f'w-full p-4 rounded-[10px] '
                        f'bg-[{Theme.PRIMARY_SOFT}] border border-[{Theme.PRIMARY_BORDER}]'
                    ), ui.column().classes('w-full gap-3'):
                        ui.label('UNREMITTED COD CASH').classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider').style(f'color: {Theme.PRIMARY};')
                        ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center;
                                        gap: 2px;
                                        padding: 2px 8px;
                                        background: {Theme.SUCCESS_BG};
                                        border: 1px solid {Theme.SUCCESS_BORDER};
                                        border-radius: 999px;
                                        color: {Theme.SUCCESS_TEXT};
                                        font-size: 11px;
                                        font-weight: 700;
                                    ">✓ Wallet Secure</span>
                                ''')

                            ui.label('222,500 VND').classes(f'{Theme.TEXT_MONO} text-4xl font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                            with ui.row().classes('w-full items-center justify-between text-sm text-[{Theme.TEXT_SECONDARY}]'):
                                ui.label('Limit Utilized: <strong>44.5%</strong>')
                                ui.label('Max <strong>500,000 VND</strong>')

                            # Progress bar
                            with ui.element('div').classes(
                                'w-full h-2 bg-[#e5e7eb] rounded-[999px] overflow-hidden'
                            ):
                                ui.element('div').classes('h-full rounded-[999px]').style(f'width: 44.5%; background: {Theme.PRIMARY};')

                            # Cap pills
                            with ui.row().classes('w-full gap-2'):
                                for text in ['COD Cap: 500,000 VND per order', 'Cash in Wallet / Pocket']:
                                    ui.html(f'''
                                        <div style="
                                            flex: 1;
                                            padding: 7px 9px;
                                            background: white;
                                            border: 1px solid {Theme.BORDER_LIGHT};
                                            border-radius: 6px;
                                            font-size: 11px;
                                            font-weight: 700;
                                            color: {Theme.TEXT_SECONDARY};
                                            text-align: center;
                                        ">{text}</div>
                                    ''')

                    # Today's Collections
                    with Card(variant='default', padding=True) as card:
                        card.__enter__()
                        with ui.column().classes('w-full gap-3'):
                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label('Today\'s Collections').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center;
                                        padding: 2px 7px;
                                        background: {Theme.MUTED_BG};
                                        border: 1px solid {Theme.BORDER_LIGHT};
                                        border-radius: 999px;
                                        color: {Theme.TEXT_SECONDARY};
                                        font-size: 11px;
                                        font-weight: 700;
                                    ">1</span>
                                ''')
                                ui.label('SETTLED ON DELIVERY').classes(f'{Theme.TEXT_CAPTION} font-extrabold').style(f'color: {Theme.INFO_TEXT};')

                            # Collection box
                            with ui.element('div').classes(
                                f'w-full p-3 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] '
                                f'border-t-3 bg-white'
                            ):
                                ui.element('div').style('border-top: 3px solid #137a48;')
                                with ui.column().classes('w-full gap-2'):
                                    with ui.row().classes('w-full items-start justify-between gap-2'):
                                        with ui.row().classes('items-center gap-2'):
                                            ui.html(f'''
                                                <div style="
                                                    text-align: center;
                                                    padding: 8px 10px;
                                                    background: {Theme.INFO_BG};
                                                    color: {Theme.INFO_TEXT};
                                                    font-family: {Theme.FONT_MONO};
                                                    font-weight: 800;
                                                    font-size: 13px;
                                                    border-radius: 6px;
                                                    white-space: pre;
                                                ">ORD-\n0001</div>
                                            ''')
                                            ui.html(f'''
                                                <span style="
                                                    display: inline-flex;
                                                    align-items: center;
                                                    padding: 2px 8px;
                                                    background: {Theme.MUTED_BG};
                                                    border: 1px solid {Theme.BORDER_LIGHT};
                                                    border-radius: 999px;
                                                    color: {Theme.TEXT_SECONDARY};
                                                    font-size: 10px;
                                                    font-weight: 700;
                                                ">COD Collection</span>
                                            ''')
                                        ui.html(f'''
                                            <div style="text-align: right;">
                                                <div style="font-size: 15px; font-weight: 800; color: {Theme.SUCCESS_TEXT};">+222,500 VND</div>
                                                <div style="font-family: {Theme.FONT_MONO}; font-size: 11px; color: {Theme.TEXT_MUTED};">RCPT-A19F2</div>
                                            </div>
                                        ''')
                                    ui.label('Nguyen Van A').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                    ui.label('123 Le Loi, D1').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                                    with ui.row().classes('w-full items-center justify-between text-sm pt-2 border-t border-[#eef0f4]'):
                                        ui.label('Timestamp: <strong>12:48 PM</strong>').classes(f'text-[{Theme.TEXT_SECONDARY}]')
                                        ui.html(f'''
                                            <span style="
                                                display: inline-flex;
                                                align-items: center;
                                                padding: 2px 7px;
                                                background: {Theme.SUCCESS_BG};
                                                border: 1px solid {Theme.SUCCESS_BORDER};
                                                border-radius: 999px;
                                                color: {Theme.SUCCESS_TEXT};
                                                font-family: {Theme.FONT_MONO};
                                                font-size: 11px;
                                                font-weight: 700;
                                            ">OTP-4821</span>
                                        ''')

                    # Shift Cash Settlement
                    with Card(variant='default', padding=True) as card:
                        card.__enter__()
                        with ui.column().classes('w-full gap-3'):
                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label('Shift Cash Settlement').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center;
                                        padding: 2px 8px;
                                        background: {Theme.WARNING_BG};
                                        border: 1px solid {Theme.WARNING_BG};
                                        border-radius: 999px;
                                        color: {Theme.WARNING_TEXT};
                                        font-size: 10px;
                                        font-weight: 800;
                                        text-transform: uppercase;
                                    ">Pending Drop</span>
                                ''')

                            ui.label('Shift Cash Deposit (VND)').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}]')

                            # Deposit input box
                            with ui.element('div').classes(
                                f'w-full p-3 rounded-[10px] border border-[{Theme.BORDER_MEDIUM}] bg-[{Theme.SUBTLE_BG}]'
                            ), ui.row().classes('w-full items-center justify-between'):
                                ui.label('222500').classes(f'{Theme.TEXT_MONO} text-2xl font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                ui.label('VND').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')

                            with ui.row().classes('w-full items-center justify-between text-sm'):
                                ui.label('Formatted: <strong>222,500 VND</strong>').classes(f'text-[{Theme.TEXT_SECONDARY}]')
                                ui.label('Match Full Unremitted').classes('font-extrabold').style(f'color: {Theme.PRIMARY};')

                            # Hub cashier drop info
                            with ui.element('div').classes(
                                f'w-full p-3 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-[{Theme.SUBTLE_BG}]'
                            ):
                                ui.label('Hub Cashier Drop / Smart Locker Deposit').classes(f'{Theme.TEXT_BODY_SM} font-extrabold').style(f'color: {Theme.INFO_TEXT};')
                                ui.label('Designated terminal: HUB-001 (Main Intake Bay)').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}] mt-1')

                            # Reconcile button
                            ui.button(
                                'RECONCILE SHIFT CASH',
                                on_click=lambda: self.on_reconcile() if self.on_reconcile else None
                            ).classes(
                                f'w-full {Theme.get_button_classes("primary", "md", True)} py-3 text-sm'
                            ).style('font-size: 13px; padding-top: 12px; padding-bottom: 12px;')

                            ui.label('Requires cashier physical handoff confirmation or automated smart deposit scan.').classes(
                                f'text-center {Theme.TEXT_CAPTION} text-[{Theme.TEXT_MUTED}] mt-2'
                            )

                shell.__exit__(None, None, None)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)