"""NiceGUI refactored view for UC #16 Financial Dashboard using new UI components (author: 524H0006)."""
from __future__ import annotations

from decimal import Decimal
from typing import Callable

from nicegui import ui

from ..controllers.management_report_controller import ManagementReportController
from ..controllers.report_filter_dto import ReportFilterDTO
from ..domain.entities.report_enums import ReconciliationStatus
from .components.ui_components import (
    Theme,
    MetricCard,
    FilterBar,
    StatusBadge,
    ModalBase,
    KPICard,
    DataTableColumns,
    ResponsiveDataTable,
    Card,
    Alert,
)


class FinancialDashboardView:
    """Refactored presentation class for UC #16 Management & Financial Reports using new UI components."""

    def __init__(
        self,
        controller: ManagementReportController,
        on_navigate: Callable[[str], None] | None = None,
    ):
        self.controller = controller
        self.on_navigate = on_navigate
        self._active_tab: str = "SALES"
        self._hub_filter: str = "ALL"
        self._date_from: str = ""
        self._date_to: str = ""
        self._remitted_cash: str = ""

        self._tabs_container = None
        self._content_container = None
        self._filter_bar: FilterBar | None = None

    def build(self) -> None:
        with ui.column().classes(f"{Theme.CONTAINER} gap-5 py-4"):
            self._build_header()
            self._build_filter_bar()
            self._build_tabs()
            self._content_container = ui.column().classes("w-full")
            self._render_report_content()

    def _build_header(self) -> None:
        with ui.row().classes(f"w-full items-start justify-between gap-4 flex-wrap {Theme.FLEX_WRAP}"):
            with ui.column().classes("gap-1"):
                ui.label("MANAGEMENT & FINANCIAL REPORTS").classes(
                    f"{Theme.TEXT_H2} text-[{Theme.TEXT_PRIMARY}] tracking-tight uppercase"
                )
                ui.label(
                    "Sales performance, capacity utilization, and immutable COD reconciliation"
                ).classes(f"{Theme.TEXT_BODY_SM} text-gray-500")

            with ui.row().classes("items-center gap-2 flex-wrap"):
                export_btn = ui.button(
                    "Export Report",
                    icon="file_download",
                    on_click=self._export_current_report,
                ).props("outline no-caps").classes(
                    f"{Theme.get_button_classes('outline', 'md')} border-[{Theme.BORDER}] bg-[{Theme.INPUT_BG}] text-[{Theme.TEXT_PRIMARY}]"
                )
                export_btn.props('test-tag=export-report-button')
                cutoff_btn = ui.button(
                    "Run Daily Cutoff Audit",
                    icon="receipt_long",
                    on_click=self._run_daily_cutoff,
                ).props("unelevated no-caps").classes(
                    f"{Theme.get_button_classes('secondary', 'md')}"
                )
                cutoff_btn.props('test-tag=run-daily-cutoff-button')

    def _build_filter_bar(self) -> None:
        """Build the filter bar using the new FilterBar component."""
        hub_options = self._hub_filter_options()

        self._filter_bar = FilterBar(
            variant='uc16',
            search_placeholder="",
            search_width="hidden",
            on_search=lambda v: None,
            on_filter_change=self._on_filter_change,
            filters=[
                {
                    'key': 'hub',
                    'type': 'select',
                    'label': 'Hub',
                    'placeholder': 'Hub: All',
                    'options': hub_options,
                    'value': self._hub_filter,
                    'width': 'w-full sm:w-56',
                },
                {
                    'key': 'date_from',
                    'type': 'date',
                    'label': 'From Date',
                    'placeholder': 'From Date',
                    'value': self._date_from,
                    'width': 'w-full sm:w-48',
                },
                {
                    'key': 'date_to',
                    'type': 'date',
                    'label': 'To Date',
                    'placeholder': 'To Date',
                    'value': self._date_to,
                    'width': 'w-full sm:w-48',
                },
                {
                    'key': 'remitted_cash',
                    'type': 'input',
                    'label': 'Remitted Cash (₫)',
                    'placeholder': 'Remitted Cash (₫)',
                    'value': self._remitted_cash,
                    'width': 'w-full sm:w-48',
                },
            ],
        )
        self._filter_bar.build()

    def _hub_filter_options(self) -> dict[str, str]:
        hubs = self.controller.list_hubs()
        options = {"ALL": f"Hub: All Hub Locations ({len(hubs)})"}
        for hub in hubs:
            options[hub.hub_id] = f"{hub.hub_id} ({hub.district})"
        return options

    def _build_tabs(self) -> None:
        self._tabs_container = ui.tabs().classes("w-full").props("dense")
        with self._tabs_container:
            ui.tab("SALES", label="SALES", icon="analytics").classes("text-sm font-bold")
            ui.tab("CAPACITY", label="CAPACITY", icon="speed").classes("text-sm font-bold")
            ui.tab("COD", label="COD RECONCILIATION", icon="receipt_long").classes("text-sm font-bold")
        self._tabs_container.bind_value(self, "_active_tab")
        self._tabs_container.on("update:model-value", self._render_report_content)

    def _render_report_content(self) -> None:
        if self._content_container is None:
            return
        self._content_container.clear()

        filters = self._build_filter_dto()

        with self._content_container:
            if self._active_tab == "SALES":
                self._render_sales_tab(filters)
            elif self._active_tab == "CAPACITY":
                self._render_capacity_tab(filters)
            elif self._active_tab == "COD":
                self._render_cod_tab(filters)

    def _build_filter_dto(self) -> ReportFilterDTO:
        hub_id = None if self._hub_filter == "ALL" else self._hub_filter
        date_from = self._date_from if self._date_from else None
        date_to = self._date_to if self._date_to else None
        remitted = Decimal(self._remitted_cash) if self._remitted_cash else None
        return ReportFilterDTO(
            hub_id=hub_id,
            date_from=date_from,
            date_to=date_to,
            remitted_cash_amount=remitted,
        )

    def _on_filter_change(self, key: str, value: str) -> None:
        if key == 'hub':
            self._hub_filter = value
        elif key == 'date_from':
            self._date_from = value
        elif key == 'date_to':
            self._date_to = value
        elif key == 'remitted_cash':
            self._remitted_cash = value
        self._render_report_content()

    def _render_sales_tab(self, filters: ReportFilterDTO) -> None:
        report = self.controller.generate_sales_report(filters)
        cancel_rate = report.cancellation_rate_percent()

        # KPI Cards using new KPICard component
        kpi_data = [
            {
                "title": "NET REVENUE",
                "value": f"{report.net_revenue:,.0f} ₫",
                "subtitle": f"{report.fulfilled_or_placed_orders} active/fulfilled orders",
                "icon": "payments",
                "icon_bg": f"bg-[{Theme.PRIMARY_BG}]",
                "icon_color": f"text-[{Theme.PRIMARY_LIGHT}]",
            },
            {
                "title": "GROSS FOOD SUBTOTAL",
                "value": f"{report.gross_food_subtotal:,.0f} ₫",
                "subtitle": f"Delivery fees: {report.total_delivery_fees:,.0f} ₫",
                "icon": "restaurant",
                "icon_bg": f"bg-[{Theme.SECONDARY_BG}]",
                "icon_color": f"text-[{Theme.SECONDARY}]",
            },
            {
                "title": "VOUCHER DISCOUNTS",
                "value": f"{report.total_voucher_discounts:,.0f} ₫",
                "subtitle": "Food-subtotal promos (A-03)",
                "icon": "local_offer",
                "icon_bg": f"bg-[{Theme.SUCCESS_BG}]",
                "icon_color": f"text-[{Theme.SUCCESS_DARK}]",
            },
            {
                "title": "CANCELLATION / FAILURE RATE",
                "value": f"{cancel_rate:.2f}%",
                "subtitle": f"{report.cancelled_or_failed_orders} of {report.total_orders} submitted",
                "icon": "cancel",
                "icon_bg": f"bg-[{Theme.ERROR_BG}]" if cancel_rate > 0 else f"bg-[{Theme.INPUT_BG}]",
                "icon_color": f"text-[{Theme.ERROR}]" if cancel_rate > 0 else f"text-[{Theme.TEXT_PRIMARY}]/70",
            },
        ]

        with ui.element("div").classes(
            f"w-full {Theme.GRID_COLS_1} {Theme.GRID_COLS_2} {Theme.GRID_COLS_4} {Theme.GRID_GAP} items-stretch"
        ):
            for kpi in kpi_data:
                KPICard(
                    title=kpi["title"],
                    value=kpi["value"],
                    subtitle=kpi["subtitle"],
                    icon=kpi["icon"],
                    icon_bg=kpi["icon_bg"],
                    icon_color=kpi["icon_color"],
                    variant='detailed',
                ).build()

        with ui.row().classes("w-full grid grid-cols-1 lg:grid-cols-2 gap-4"):
            with ui.column().classes(
                f"bg-white rounded-xl border border-[{Theme.BORDER}] p-6 shadow-sm gap-4"
            ):
                ui.label("REVENUE BY VIRTUAL BRAND").classes(
                    f"text-base font-extrabold text-[{Theme.TEXT_PRIMARY}] uppercase"
                )
                if not report.revenue_by_brand:
                    ui.label("No submitted brand revenue in selected range.").classes(
                        f"text-sm text-[{Theme.TEXT_MUTED}]"
                    )
                else:
                    max_rev = max(float(v) for v in report.revenue_by_brand.values()) or 1.0
                    for brand_label, amount in sorted(
                        report.revenue_by_brand.items(), key=lambda kv: kv[1], reverse=True
                    ):
                        with ui.column().classes("w-full gap-1"):
                            with ui.row().classes("w-full justify-between text-sm"):
                                ui.label(brand_label).classes(f"font-semibold text-[{Theme.TEXT_PRIMARY}]")
                                ui.label(f"{amount:,.0f} ₫").classes(
                                    f"font-mono font-bold text-[{Theme.TEXT_PRIMARY}]"
                                )
                            ui.linear_progress(
                                value=float(amount) / max_rev,
                                show_value=False,
                                color="orange",
                            ).classes("w-full rounded-full")

            with ui.column().classes(
                f"bg-white rounded-xl border border-[{Theme.BORDER}] p-6 shadow-sm gap-4"
            ):
                ui.label("TOP SELLING MENU ITEMS").classes(
                    f"text-base font-extrabold text-[{Theme.TEXT_PRIMARY}] uppercase"
                )
                if not report.quantity_by_item:
                    ui.label("No item sales recorded in selected range.").classes(
                        f"text-sm text-[{Theme.TEXT_MUTED}]"
                    )
                else:
                    for item_name, qty in sorted(
                        report.quantity_by_item.items(), key=lambda kv: kv[1], reverse=True
                    ):
                        with ui.row().classes(
                            f"w-full items-center justify-between py-2 border-b border-[{Theme.BORDER}]"
                        ):
                            ui.label(item_name).classes(f"text-sm font-medium text-[{Theme.TEXT_PRIMARY}]")
                            ui.label(f"{qty} units").classes(
                                f"px-2.5 py-0.5 rounded-full bg-[{Theme.INPUT_BG}] text-[{Theme.TEXT_PRIMARY}] "
                                "font-mono text-xs font-bold"
                            )

    def _render_capacity_tab(self, filters: ReportFilterDTO) -> None:
        hub_reports = self.controller.generate_hub_utilization_report(filters)
        total_active = sum(h.active_orders for h in hub_reports)
        total_capacity = sum(h.max_capacity for h in hub_reports)
        busy_hubs = sum(1 for h in hub_reports if h.is_busy)

        kpi_data = [
            {
                "title": "MONITORED HUBS",
                "value": str(len(hub_reports)),
                "subtitle": "Cloud kitchen nodes online",
                "icon": "hub",
                "icon_bg": f"bg-[{Theme.SECONDARY_BG}]",
                "icon_color": f"text-[{Theme.SECONDARY}]",
            },
            {
                "title": "ACTIVE KITCHEN ORDERS",
                "value": str(total_active),
                "subtitle": "Live orders currently in queue",
                "icon": "soup_kitchen",
                "icon_bg": f"bg-[{Theme.PRIMARY_BG}]",
                "icon_color": f"text-[{Theme.PRIMARY_LIGHT}]",
            },
            {
                "title": "TOTAL CAPACITY SLOTS",
                "value": str(total_capacity),
                "subtitle": "90% BUSY throttle threshold",
                "icon": "speed",
                "icon_bg": f"bg-[{Theme.SUCCESS_BG}]",
                "icon_color": f"text-[{Theme.SUCCESS_DARK}]",
            },
            {
                "title": "THROTTLED HUBS (>=90%)",
                "value": str(busy_hubs),
                "subtitle": "Auto-rejecting new orders" if busy_hubs else "All hubs accepting orders",
                "icon": "warning" if busy_hubs else "check_circle",
                "icon_bg": f"bg-[{Theme.ERROR_BG}]" if busy_hubs else f"bg-[{Theme.SUCCESS_BG}]",
                "icon_color": f"text-[{Theme.ERROR}]" if busy_hubs else f"text-[{Theme.SUCCESS_TEXT}]",
            },
        ]

        with ui.element("div").classes(
            f"w-full {Theme.GRID_COLS_1} {Theme.GRID_COLS_2} {Theme.GRID_COLS_4} {Theme.GRID_GAP} items-stretch"
        ):
            for kpi in kpi_data:
                KPICard(
                    title=kpi["title"],
                    value=kpi["value"],
                    subtitle=kpi["subtitle"],
                    icon=kpi["icon"],
                    icon_bg=kpi["icon_bg"],
                    icon_color=kpi["icon_color"],
                    variant='detailed',
                ).build()

        with ui.column().classes(
            f"w-full bg-white rounded-xl border border-[{Theme.BORDER}] p-6 shadow-sm gap-4"
        ):
            ui.label("LIVE HUB CAPACITY UTILIZATION & THROTTLE MONITOR").classes(
                f"text-lg font-extrabold text-[{Theme.TEXT_PRIMARY}] uppercase tracking-tight"
            )
            for hub in hub_reports:
                ratio = max(0.0, min(1.0, float(hub.utilization_percent) / 100.0))
                with ui.column().classes(
                    f"w-full bg-[{Theme.INPUT_BG}] border border-[{Theme.BORDER}] p-4 rounded-lg gap-2"
                ):
                    with ui.row().classes("w-full items-center justify-between flex-wrap gap-2"):
                        with ui.row().classes("items-center gap-2"):
                            ui.label(f"{hub.hub_id} — {hub.hub_name} ({hub.district})").classes(
                                f"text-sm font-bold text-[{Theme.TEXT_PRIMARY}]"
                            )
                            if hub.is_busy:
                                ui.label("BUSY (>=90%)").classes(
                                    f"px-2 py-0.5 rounded bg-[{Theme.ERROR_BG}] border border-[{Theme.ERROR_BORDER}] "
                                    f"text-[{Theme.ERROR}] text-xs font-bold uppercase"
                                )
                            else:
                                ui.label("NORMAL").classes(
                                    f"px-2 py-0.5 rounded bg-[{Theme.SUCCESS_BG}] border border-[{Theme.SUCCESS_BORDER}] "
                                    f"text-[{Theme.SUCCESS_TEXT}] text-xs font-bold uppercase"
                                )
                        ui.label(
                            f"Active: {hub.active_orders}/{hub.max_capacity} "
                            f"({hub.utilization_percent:.1f}%) • Period Orders: {hub.period_order_count}"
                        ).classes(f"text-xs font-mono font-semibold text-[{Theme.TEXT_MUTED}]")

                    ui.linear_progress(
                        value=ratio,
                        show_value=False,
                        color="negative" if hub.is_busy else "positive",
                    ).classes("w-full rounded-full")

    def _render_cod_tab(self, filters: ReportFilterDTO) -> None:
        report = self.controller.generate_cod_reconciliation_report(filters)
        archived_snapshots = self.controller.list_archived_snapshots()

        # KPI Cards for COD tab
        kpi_data = [
            {
                "title": "TOTAL COD ORDERS",
                "value": str(report.total_cod_orders),
                "subtitle": "In selected period",
                "icon": "receipt_long",
                "icon_bg": f"bg-[{Theme.SECONDARY_BG}]",
                "icon_color": f"text-[{Theme.SECONDARY}]",
            },
            {
                "title": "EXPECTED COD",
                "value": f"{report.expected_cod_amount:,.0f} ₫",
                "subtitle": "Sum of COD order totals",
                "icon": "payments",
                "icon_bg": f"bg-[{Theme.PRIMARY_BG}]",
                "icon_color": f"text-[{Theme.PRIMARY_LIGHT}]",
            },
            {
                "title": "COLLECTED COD",
                "value": f"{report.collected_cod_amount:,.0f} ₫",
                "subtitle": "From shipper collections",
                "icon": "account_balance_wallet",
                "icon_bg": f"bg-[{Theme.SUCCESS_BG}]",
                "icon_color": f"text-[{Theme.SUCCESS_TEXT}]",
            },
            {
                "title": "REMITTED CASH",
                "value": f"{report.remitted_cash_amount:,.0f} ₫",
                "subtitle": "Declared by shipper",
                "icon": "attach_money",
                "icon_bg": f"bg-[{Theme.INPUT_BG}]",
                "icon_color": f"text-[{Theme.TEXT_PRIMARY}]",
            },
        ]

        with ui.element("div").classes(
            f"w-full {Theme.GRID_COLS_1} {Theme.GRID_COLS_2} {Theme.GRID_COLS_4} {Theme.GRID_GAP} items-stretch"
        ):
            for kpi in kpi_data:
                KPICard(
                    title=kpi["title"],
                    value=kpi["value"],
                    subtitle=kpi["subtitle"],
                    icon=kpi["icon"],
                    icon_bg=kpi["icon_bg"],
                    icon_color=kpi["icon_color"],
                    variant='detailed',
                ).build()

        # Variance Alert Card
        is_variance = report.status == ReconciliationStatus.VARIANCE_DETECTED
        with Card(variant='elevated').classes("w-full"):
            with ui.row().classes("w-full items-center justify-between flex-wrap gap-3 p-4"):
                with ui.row().classes("items-center gap-3"):
                    ui.icon("warning" if is_variance else "check_circle").classes(
                        f"text-xl {'text-[{Theme.ERROR}]' if is_variance else f'text-[{Theme.SUCCESS_TEXT}]'}"
                    )
                    with ui.column().classes("gap-0.5"):
                        ui.label(
                            "VARIANCE DETECTED — RECONCILIATION REQUIRED"
                            if is_variance
                            else "RECONCILIATION BALANCED — NO VARIANCE"
                        ).classes(
                            f"text-sm font-bold {'text-[{Theme.ERROR}]' if is_variance else f'text-[{Theme.SUCCESS_TEXT}]'}"
                        )
                        ui.label(
                            f"Variance: {report.variance_amount:,.0f} ₫"
                        ).classes(f"text-xs text-[{Theme.TEXT_MUTED}]")

                if is_variance:
                    ui.button(
                        "Run Daily Cutoff Audit",
                        icon="receipt_long",
                        on_click=self._run_daily_cutoff,
                    ).props("unelevated no-caps").classes(
                        f"{Theme.get_button_classes('secondary', 'md')}"
                    ).props('test-tag=run-cutoff-from-alert-button')

        # Hub Breakdown
        with ui.column().classes("w-full gap-3"):
            ui.label("HUB-LEVEL COD RECONCILIATION BREAKDOWN").classes(
                f"text-lg font-extrabold text-[{Theme.TEXT_PRIMARY}] uppercase tracking-tight"
            )
            for hub in report.hub_breakdown:
                hub_cod = hub.cod_reconciliation
                hub_pct = hub_cod.reconciliation_percentage()
                hub_variance = hub_cod.status == ReconciliationStatus.VARIANCE_DETECTED

                with ui.column().classes(
                    f"w-full bg-white rounded-xl border border-[{Theme.BORDER}] p-5 shadow-sm gap-3"
                ):
                    with ui.row().classes("w-full items-center justify-between flex-wrap gap-2"):
                        with ui.row().classes("items-center gap-2"):
                            ui.label(f"{hub.hub_id} ({hub.hub_name})").classes(
                                f"text-sm font-semibold text-[{Theme.TEXT_PRIMARY}]"
                            )
                            if hub_variance:
                                ui.label(
                                    f"Alert: {hub_cod.variance_amount:,.0f} ₫"
                                ).classes(
                                    f"px-2 py-0.5 rounded bg-[{Theme.ERROR_BG}] border border-[{Theme.ERROR_BORDER}] "
                                    f"text-[{Theme.ERROR}] text-xs font-bold uppercase"
                                )
                            elif hub_cod.status == ReconciliationStatus.RECONCILED:
                                ui.label("Balanced").classes(
                                    f"px-2 py-0.5 rounded bg-[{Theme.SUCCESS_BG}] border border-[{Theme.SUCCESS_BORDER}] "
                                    f"text-[{Theme.SUCCESS_TEXT}] text-xs font-bold uppercase"
                                )
                            else:
                                ui.label("No COD Orders").classes(
                                    f"px-2 py-0.5 rounded bg-[{Theme.INPUT_BG}] border border-[{Theme.BORDER}] "
                                    f"text-[{Theme.TEXT_PRIMARY}]/70 text-xs font-semibold uppercase"
                                )
                        ui.label(
                            f"{hub_cod.expected_cod_amount:,.0f} ₫ • "
                            f"Reconciled: {hub_pct * 100:.1f}%"
                        ).classes(f"text-xs font-medium text-[{Theme.TEXT_MUTED}]")

                    ui.linear_progress(
                        value=hub_pct,
                        show_value=False,
                        color="negative" if hub_variance else "positive",
                    ).classes("w-full rounded-full")

        # Immutable Archived COD Reconciliation Ledger Table
        with ui.column().classes(
            f"w-full bg-white rounded-xl border border-[{Theme.BORDER}] shadow-sm overflow-hidden"
        ):
            with ui.column().classes(f"p-5 border-b border-[{Theme.BORDER}] gap-0.5"):
                ui.label("IMMUTABLE DAILY CUTOFF & COD RECONCILIATION LEDGER").classes(
                    f"text-lg font-extrabold text-[{Theme.TEXT_PRIMARY}] uppercase tracking-tight"
                )
                ui.label(
                    "Locked financial snapshots persisted for shift audit compliance"
                ).classes(f"text-xs text-[{Theme.TEXT_MUTED}]")

            if not archived_snapshots:
                with ui.column().classes(f"w-full items-center py-8 text-[{Theme.TEXT_MUTED}] gap-1"):
                    ui.icon("receipt_long").classes(f"text-3xl text-[{Theme.BORDER}]")
                    ui.label(
                        "No locked snapshots yet. Click 'Run Daily Cutoff Audit' to archive one."
                    )
            else:
                # Table header
                with ui.row().classes(
                    f"w-full bg-[{Theme.INPUT_BG}] border-b border-[{Theme.BORDER}] px-4 py-3 text-xs "
                    f"font-bold uppercase tracking-wider text-[{Theme.TEXT_MUTED}]"
                ):
                    ui.label("SNAPSHOT ID").classes("w-40")
                    ui.label("HUB").classes("w-32")
                    ui.label("EXPECTED COD").classes("w-32 text-right")
                    ui.label("REMITTED").classes("w-32 text-right")
                    ui.label("VARIANCE").classes("w-28 text-right")
                    ui.label("STATUS").classes("flex-1 text-center")
                    ui.label("ACTIONS").classes("w-28 text-right")

                for snap in reversed(archived_snapshots):
                    is_var = snap.status == ReconciliationStatus.VARIANCE_DETECTED
                    row_bg = f"bg-[{Theme.ERROR_BG}]/30" if is_var else f"hover:bg-[{Theme.INPUT_BG}]"
                    with ui.row().classes(
                        f"w-full px-4 py-3 items-center border-b border-[{Theme.BORDER}] {row_bg}"
                    ):
                        ui.label(snap.snapshot_id[:16]).classes(
                            f"w-40 font-mono text-xs font-semibold text-[{Theme.TEXT_PRIMARY}]"
                        )
                        ui.label(snap.hub_id or "ALL HUBS").classes(
                            f"w-32 text-xs font-semibold text-[{Theme.TEXT_MUTED}]"
                        )
                        ui.label(f"{snap.expected_cod_amount:,.0f} ₫").classes(
                            f"w-32 text-right font-mono text-xs font-medium text-[{Theme.TEXT_PRIMARY}]"
                        )
                        ui.label(f"{snap.remitted_cash_amount:,.0f} ₫").classes(
                            f"w-32 text-right font-mono text-xs text-[{Theme.TEXT_MUTED}]"
                        )
                        ui.label(f"{snap.variance_amount:,.0f} ₫").classes(
                            f"w-28 text-right font-mono text-xs font-bold "
                            f"{'text-[{Theme.ERROR}]' if is_var else f'text-[{Theme.TEXT_MUTED}]'}"
                        )
                        with ui.row().classes("flex-1 justify-center"):
                            pill_cls = (
                                f"bg-[{Theme.ERROR_BG}] text-[{Theme.ERROR}] border-[{Theme.ERROR_BORDER}]"
                                if is_var
                                else f"bg-[{Theme.SUCCESS_BG}] text-[{Theme.SUCCESS_TEXT}] border-[{Theme.SUCCESS_BORDER}]"
                            )
                            ui.label(snap.status.value).classes(
                                f"px-2.5 py-0.5 rounded-full border text-xs font-semibold {pill_cls}"
                            )
                        with ui.row().classes("w-28 justify-end"):
                            view_slip_btn = ui.button(
                                "View Slip",
                                icon="visibility",
                                on_click=lambda s=snap: self._open_snapshot_slip_dialog(s),
                            ).props("outline dense no-caps").classes(
                                f"text-xs text-[{Theme.TEXT_MUTED}] border-[{Theme.BORDER}] rounded-lg px-2"
                            )
                            view_slip_btn.props(f'test-tag=view-slip-{snap.snapshot_id[:16]}-button')

    def _run_daily_cutoff(self) -> None:
        try:
            filters = self._build_filter_dto()
            if filters.remitted_cash_amount is None:
                preview = self.controller.generate_cod_reconciliation_report(filters)
                filters.remitted_cash_amount = preview.remitted_cash_amount
            snapshot = self.controller.run_daily_cutoff_audit(filters)
            ui.notify(
                f"Daily Cutoff locked: {snapshot.snapshot_id[:16]} ({snapshot.status.value})",
                type="positive"
                if snapshot.status != ReconciliationStatus.VARIANCE_DETECTED
                else "warning",
            )
            self._render_report_content()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _open_snapshot_slip_dialog(self, snapshot) -> None:
        with ModalBase(
            title="IMMUTABLE DAILY CUTOFF AUDIT SLIP",
            subtitle=f"Snapshot ID: {snapshot.snapshot_id}",
            width="500px",
        ) as modal:
            with ui.column().classes("w-full p-6 gap-3"):
                ui.separator()
                rows = [
                    ("Hub Scope", snapshot.hub_id or "Platform-Wide"),
                    ("COD Orders", str(snapshot.total_cod_orders)),
                    ("Expected COD", f"{snapshot.expected_cod_amount:,.0f} ₫"),
                    ("Collected COD", f"{snapshot.collected_cod_amount:,.0f} ₫"),
                    ("Remitted Cash", f"{snapshot.remitted_cash_amount:,.0f} ₫"),
                    ("Variance", f"{snapshot.variance_amount:,.0f} ₫"),
                    ("Reconciliation Status", snapshot.status.value),
                    ("Ledger State", snapshot.state.value),
                    ("Locked in Ledger", "YES (Immutable)" if snapshot.is_locked_in_ledger else "NO"),
                ]
                for label, val in rows:
                    with ui.row().classes("w-full justify-between text-xs"):
                        ui.label(label).classes(f"text-[{Theme.TEXT_MUTED}] font-medium")
                        ui.label(val).classes(f"font-mono font-bold text-[{Theme.TEXT_PRIMARY}]")
                with ui.row().classes("w-full justify-end mt-2"):
                    close_slip_btn = ui.button("Close", on_click=modal.close).props("outline no-caps").classes(
                        f"text-[{Theme.TEXT_MUTED}] border-[{Theme.BORDER}]"
                    )
                    close_slip_btn.props('test-tag=close-snapshot-slip-button')
        modal.open()

    def _export_current_report(self) -> None:
        ui.notify(
            f"Prepared {self._active_tab} management report export for hub scope '{self._hub_filter}'.",
            type="info",
        )