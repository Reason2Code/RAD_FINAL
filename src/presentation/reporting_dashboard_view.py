"""NiceGUI dashboard view for UC #16 Management & Financial Reports (author: 524H0006)."""
from __future__ import annotations

from datetime import datetime, timezone

from nicegui import ui

from .components.ui_components import Theme
from ..controllers.management_report_controller import ManagementReportController
from ..controllers.report_filter_dto import ReportFilterDTO
from ..domain.entities.report_enums import ReconciliationStatus


class ReportingDashboardView:
    """Presentation class for UC #16 Management & Financial Reports using NiceGUI."""

    def __init__(self, controller: ManagementReportController):
        self.controller = controller
        self._active_tab: str = "COD"
        self._hub_filter: str = "ALL"
        self._start_date_str: str = ""
        self._end_date_str: str = ""
        self._remitted_cash_value: float | None = None

        self._tabs_container = None
        self._content_container = None
        self._remitted_input = None

    def build(self) -> None:
        with ui.element("div").classes(f"w-full min-h-screen bg-[{Theme.BACKGROUND}] p-6"):
            with ui.column().classes("w-full max-w-7xl mx-auto gap-5"):
                self._build_header()
                self._tabs_container = ui.row().classes(
                    f"w-full bg-[{Theme.INPUT_BG}] border border-[{Theme.BORDER}] p-1.5 rounded-xl items-center gap-1.5 flex-wrap"
                )
                self._build_filter_toolbar()
                self._content_container = ui.column().classes("w-full gap-5")

                self._render_tabs()
                self._render_report_content()

    def _build_header(self) -> None:
        with ui.row().classes("w-full items-start justify-between gap-4 flex-wrap"):
            with ui.column().classes("gap-1"):
                ui.label("MANAGEMENT & FINANCIAL REPORTS").classes(
                    f"text-2xl sm:text-3xl font-extrabold text-[{Theme.TEXT_PRIMARY}] tracking-tight uppercase"
                )
                ui.label(
                    "Operational Analytics, Hub Capacity & Financial Reconciliation"
                ).classes(f"text-sm text-[{Theme.TEXT_PRIMARY}]/70")

            export_btn = ui.button(
                "Export Report",
                icon="download",
                on_click=self._export_current_report,
            ).props("outline no-caps").classes(
                f"bg-[{Theme.INPUT_BG}] text-[{Theme.TEXT_PRIMARY}] border border-[{Theme.BORDER}] rounded-lg font-medium px-4 h-12"
            ).props('no-caps')
            export_btn.props('test-tag=export-report-button')

    def _build_filter_toolbar(self) -> None:
        hub_reports = self.controller.generate_hub_utilization_report()
        hub_options = {"ALL": f"Hub: All Locations ({len(hub_reports)})"}
        for hub in hub_reports:
            hub_options[hub.hub_id] = f"{hub.hub_id} ({hub.district})"

        with ui.row().classes(
            f"w-full bg-[{Theme.INPUT_BG}] border border-[{Theme.BORDER}] p-3.5 rounded-xl shadow-sm "
            "items-center justify-between gap-3 flex-wrap"
        ):
            with ui.row().classes("items-center gap-3 flex-wrap flex-1"):
                start_date_input = ui.input(
                    "Start Date (YYYY-MM-DD)",
                    placeholder="2026-11-01",
                    on_change=lambda e: setattr(self, "_start_date_str", str(e.value or "")),
                ).props("outlined dense clearable bg-color=white").classes("w-full sm:w-48 h-12")
                start_date_input.props('test-tag=start-date-input')

                end_date_input = ui.input(
                    "End Date (YYYY-MM-DD)",
                    placeholder="2026-11-30",
                    on_change=lambda e: setattr(self, "_end_date_str", str(e.value or "")),
                ).props("outlined dense clearable bg-color=white").classes("w-full sm:w-48 h-12")
                end_date_input.props('test-tag=end-date-input')

                hub_select = ui.select(
                    options=hub_options,
                    value=self._hub_filter,
                    on_change=self._on_hub_change,
                ).props("outlined dense bg-color=white").classes("w-full sm:w-56 h-12")
                hub_select.props('test-tag=hub-filter-select')

                self._remitted_input = (
                    ui.number(
                        "Remitted COD Cash (VND)",
                        placeholder="Optional override",
                        min=0,
                        step=1000,
                        on_change=self._on_remitted_change,
                    )
                    .props("outlined dense clearable bg-color=white")
                    .classes("w-full sm:w-52 h-12")
                )
                self._remitted_input.props('test-tag=remitted-cash-input')

            generate_btn = ui.button(
                "Generate Report",
                icon="sync",
                on_click=self._render_report_content,
            ).props("unelevated no-caps").classes(
                f"bg-[{Theme.PRIMARY_LIGHT}] text-white font-semibold px-5 rounded-lg h-12"
            ).props('no-caps')
            generate_btn.props('test-tag=generate-report-button')

    def _render_tabs(self) -> None:
        if self._tabs_container is None:
            return
        self._tabs_container.clear()

        tab_specs = [
            ("SALES", "Sales & Revenue", "query_stats"),
            ("CAPACITY", "Kitchen Capacity", "countertops"),
            ("COD", "COD Cash Audit", "point_of_sale"),
        ]
        with self._tabs_container:
            for key, label, icon_name in tab_specs:
                active = self._active_tab == key
                btn = ui.button(
                    label,
                    icon=icon_name,
                    on_click=lambda k=key: self._select_tab(k),
                )
                btn.props(f'test-tag=tab-{key.lower()}-button')
                if active:
                    btn.props("unelevated no-caps").classes(
                        f"bg-[{Theme.PRIMARY_LIGHT}] text-white font-semibold rounded-lg px-4 h-10"
                    )
                else:
                    btn.props("flat no-caps").classes(
                        f"text-[{Theme.TEXT_PRIMARY}]/70 rounded-lg px-4 h-10 hover:bg-[{Theme.BORDER}]"
                    )

    def _select_tab(self, tab_key: str) -> None:
        self._active_tab = tab_key
        self._render_tabs()
        self._render_report_content()

    def _on_hub_change(self, event) -> None:
        self._hub_filter = str(event.value or "ALL")
        self._render_report_content()

    def _on_remitted_change(self, event) -> None:
        self._remitted_cash_value = float(event.value) if event.value not in (None, "") else None

    def _build_filter_dto(self, hub_override: str | None = None) -> ReportFilterDTO:
        hub_id = (
            hub_override
            if hub_override is not None
            else (None if self._hub_filter == "ALL" else self._hub_filter)
        )
        start_dt = self._parse_date(self._start_date_str, end_of_day=False)
        end_dt = self._parse_date(self._end_date_str, end_of_day=True)
        remitted = (
            str(self._remitted_cash_value) if self._remitted_cash_value is not None else None
        )
        return ReportFilterDTO(
            hub_id=hub_id,
            start_date=start_dt,
            end_date=end_dt,
            remitted_cash_amount=remitted,
        )

    @staticmethod
    def _parse_date(raw: str, end_of_day: bool) -> datetime | None:
        cleaned = raw.strip()
        if not cleaned:
            return None
        parsed = datetime.strptime(cleaned, "%Y-%m-%d").replace(tzinfo=timezone.utc)
        if end_of_day:
            return parsed.replace(hour=23, minute=59, second=59)
        return parsed

    def _render_report_content(self) -> None:
        if self._content_container is None:
            return
        self._content_container.clear()

        try:
            filters = self._build_filter_dto()
        except ValueError:
            ui.notify("Invalid date format. Use YYYY-MM-DD (e.g. 2026-11-28).", type="negative")
            return

        with self._content_container:
            try:
                if self._active_tab == "SALES":
                    self._render_sales_tab(filters)
                elif self._active_tab == "CAPACITY":
                    self._render_capacity_tab(filters)
                else:
                    self._render_cod_tab(filters)
            except ValueError as exc:
                ui.notify(str(exc), type="negative")

    def _render_cod_tab(self, filters: ReportFilterDTO) -> None:
        cod_report = self.controller.generate_cod_reconciliation_report(filters)
        hub_reports = self.controller.generate_hub_utilization_report(
            ReportFilterDTO(start_date=filters.start_date, end_date=filters.end_date)
        )
        archived_snapshots = self.controller.list_archived_ledgers(hub_id=filters.hub_id)

        reconciled_pct = (
            float(cod_report.remitted_cash_amount) * 100.0 / float(cod_report.expected_cod_amount)
            if cod_report.expected_cod_amount > 0
            else 100.0
        )
        has_variance = cod_report.status == ReconciliationStatus.VARIANCE_DETECTED

        # 4 KPI Cards Row (matching Stitch COD Cash Audit design)
        with ui.element("div").classes(
            "w-full grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 items-stretch"
        ):
            self._kpi_card(
                title="TOTAL COD EXPECTED",
                value=f"{cod_report.expected_cod_amount:,.0f} ₫",
                subtitle=f"{cod_report.total_cod_orders} COD orders processed",
                icon_name="account_balance_wallet",
                icon_classes=f"bg-[{Theme.PRIMARY_BG}] text-[{Theme.PRIMARY_LIGHT}]",
            )
            self._kpi_card(
                title="SETTLED / REMITTED CASH",
                value=f"{cod_report.remitted_cash_amount:,.0f} ₫",
                subtitle=f"{min(reconciled_pct, 100.0):.1f}% reconciled to ledger",
                icon_name="verified",
                icon_classes=f"bg-[{Theme.SUCCESS_BG}] text-[{Theme.SUCCESS_TEXT}]",
                subtitle_classes=f"text-[{Theme.SUCCESS_TEXT}] font-semibold",
            )
            self._kpi_card(
                title="UNRECONCILED VARIANCE",
                value=f"{cod_report.variance_amount:,.0f} ₫",
                subtitle=(
                    f"FLAGGED • {cod_report.status.value}"
                    if has_variance
                    else f"{cod_report.status.value}"
                ),
                icon_name="warning" if has_variance else "check_circle",
                icon_classes=f"bg-[{Theme.ERROR_BG}] text-[{Theme.ERROR}]"
                if has_variance
                else f"bg-[{Theme.SUCCESS_BG}] text-[{Theme.SUCCESS_TEXT}]",
                title_classes=f"text-[{Theme.ERROR}]" if has_variance else f"text-[{Theme.TEXT_PRIMARY}]/70",
                value_classes=f"text-[{Theme.ERROR}]" if has_variance else f"text-[{Theme.TEXT_PRIMARY}]",
                subtitle_classes=f"text-[{Theme.ERROR}] font-semibold"
                if has_variance
                else f"text-[{Theme.SUCCESS_TEXT}] font-semibold",
            )
            self._kpi_card(
                title="ARCHIVED AUDIT LEDGER",
                value=f"{len(archived_snapshots)} snapshots",
                subtitle="Locked immutable daily cutoffs",
                icon_name="lock",
                icon_classes=f"bg-[{Theme.INPUT_BG}] text-[{Theme.TEXT_PRIMARY}]/70",
            )

        # COD Settlement Summary by Hub Card
        with ui.column().classes(
            f"w-full bg-white rounded-xl border border-[{Theme.BORDER}] p-6 shadow-sm gap-4"
        ):
            with ui.row().classes("w-full items-center justify-between gap-3 flex-wrap"):
                with ui.column().classes("gap-0.5"):
                    ui.label("COD SETTLEMENT SUMMARY BY HUB").classes(
                        f"text-lg font-extrabold text-[{Theme.TEXT_PRIMARY}] uppercase tracking-tight"
                    )
                    ui.label(
                        f"Real-time COD audit across {len(hub_reports)} operational dispatch hubs"
                    ).classes(f"text-xs text-[{Theme.TEXT_PRIMARY}]/70")

                cutoff_btn = ui.button(
                    "Run Daily Cutoff Audit (Lock Ledger)",
                    icon="gavel",
                    on_click=self._run_daily_cutoff,
                ).props("unelevated no-caps").classes(
                    f"bg-[{Theme.INPUT_BG}] text-[{Theme.TEXT_PRIMARY}] border border-[{Theme.BORDER}] text-xs font-semibold px-4 rounded-lg"
                )
                cutoff_btn.props('test-tag=run-daily-cutoff-button')

            for hub in hub_reports:
                hub_cod = self.controller.generate_cod_reconciliation_report(
                    self._build_filter_dto(hub_override=hub.hub_id)
                )
                hub_pct = (
                    float(hub_cod.remitted_cash_amount) / float(hub_cod.expected_cod_amount)
                    if hub_cod.expected_cod_amount > 0
                    else 1.0
                )
                hub_pct = max(0.0, min(1.0, hub_pct))
                hub_variance = hub_cod.status == ReconciliationStatus.VARIANCE_DETECTED

                with ui.column().classes(
                    f"w-full bg-[{Theme.INPUT_BG}] border border-[{Theme.BORDER}] p-3.5 rounded-lg gap-2"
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
                        ).classes(f"text-xs font-medium text-[{Theme.TEXT_PRIMARY}]/70")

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
                ).classes(f"text-xs text-[{Theme.TEXT_PRIMARY}]/70")

            if not archived_snapshots:
                with ui.column().classes(f"w-full items-center py-8 text-[{Theme.TEXT_PRIMARY}]/70 gap-1"):
                    ui.icon("receipt_long").classes(f"text-3xl text-[{Theme.BORDER}]")
                    ui.label(
                        "No locked snapshots yet. Click 'Run Daily Cutoff Audit' to archive one."
                    )
            else:
                with ui.row().classes(
                    f"w-full bg-[{Theme.BG_SECONDARY_LIGHT}] border-b border-[{Theme.BORDER}] px-4 py-3 text-xs "
                    f"font-bold uppercase tracking-wider text-[{Theme.TEXT_PRIMARY}]/70"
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
                            f"w-32 text-xs font-semibold text-[{Theme.TEXT_PRIMARY}]/70"
                        )
                        ui.label(f"{snap.expected_cod_amount:,.0f} ₫").classes(
                            f"w-32 text-right font-mono text-xs font-medium text-[{Theme.TEXT_PRIMARY}]"
                        )
                        ui.label(f"{snap.remitted_cash_amount:,.0f} ₫").classes(
                            f"w-32 text-right font-mono text-xs text-[{Theme.TEXT_PRIMARY}]/70"
                        )
                        ui.label(f"{snap.variance_amount:,.0f} ₫").classes(
                            f"w-28 text-right font-mono text-xs font-bold "
                            f"{'text-[{Theme.ERROR}]' if is_var else f'text-[{Theme.TEXT_PRIMARY}]/70'}"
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
                                f"text-xs text-[{Theme.TEXT_PRIMARY}]/70 border-[{Theme.BORDER}] rounded-lg px-2"
                            )
                            view_slip_btn.props(f'test-tag=view-slip-{snap.snapshot_id[:16]}-button')

    def _render_sales_tab(self, filters: ReportFilterDTO) -> None:
        report = self.controller.generate_sales_report(filters)
        cancel_rate = report.cancellation_rate_percent()

        with ui.element("div").classes(
            "w-full grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 items-stretch"
        ):
            self._kpi_card(
                title="NET REVENUE",
                value=f"{report.net_revenue:,.0f} ₫",
                subtitle=f"{report.fulfilled_or_placed_orders} active/fulfilled orders",
                icon_name="payments",
                icon_classes=f"bg-[{Theme.PRIMARY_BG}] text-[{Theme.PRIMARY_LIGHT}]",
            )
            self._kpi_card(
                title="GROSS FOOD SUBTOTAL",
                value=f"{report.gross_food_subtotal:,.0f} ₫",
                subtitle=f"Delivery fees: {report.total_delivery_fees:,.0f} ₫",
                icon_name="restaurant",
                icon_classes=f"bg-[{Theme.SECONDARY_BG}] text-[{Theme.SECONDARY}]",
            )
            self._kpi_card(
                title="VOUCHER DISCOUNTS",
                value=f"{report.total_voucher_discounts:,.0f} ₫",
                subtitle="Food-subtotal promos (A-03)",
                icon_name="local_offer",
                icon_classes=f"bg-[{Theme.SUCCESS_BG}] text-[{Theme.SUCCESS_DARK}]",
            )
            self._kpi_card(
                title="CANCELLATION / FAILURE RATE",
                value=f"{cancel_rate:.2f}%",
                subtitle=f"{report.cancelled_or_failed_orders} of {report.total_orders} submitted",
                icon_name="cancel",
                icon_classes=f"bg-[{Theme.ERROR_BG}] text-[{Theme.ERROR}]"
                if cancel_rate > 0
                else f"bg-[{Theme.INPUT_BG}] text-[{Theme.TEXT_PRIMARY}]/70",
            )

        with ui.row().classes("w-full grid grid-cols-1 lg:grid-cols-2 gap-4"):
            with ui.column().classes(
                f"bg-white rounded-xl border border-[{Theme.BORDER}] p-6 shadow-sm gap-4"
            ):
                ui.label("REVENUE BY VIRTUAL BRAND").classes(
                    f"text-base font-extrabold text-[{Theme.TEXT_PRIMARY}] uppercase"
                )
                if not report.revenue_by_brand:
                    ui.label("No submitted brand revenue in selected range.").classes(
                        f"text-sm text-[{Theme.TEXT_PRIMARY}]/70"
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
                        f"text-sm text-[{Theme.TEXT_PRIMARY}]/70"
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

        with ui.element("div").classes(
            "w-full grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 items-stretch"
        ):
            self._kpi_card(
                title="MONITORED HUBS",
                value=str(len(hub_reports)),
                subtitle="Cloud kitchen nodes online",
                icon_name="hub",
                icon_classes=f"bg-[{Theme.SECONDARY_BG}] text-[{Theme.SECONDARY}]",
            )
            self._kpi_card(
                title="ACTIVE KITCHEN ORDERS",
                value=str(total_active),
                subtitle="Live orders currently in queue",
                icon_name="soup_kitchen",
                icon_classes=f"bg-[{Theme.PRIMARY_BG}] text-[{Theme.PRIMARY_LIGHT}]",
            )
            self._kpi_card(
                title="TOTAL CAPACITY SLOTS",
                value=str(total_capacity),
                subtitle="90% BUSY throttle threshold",
                icon_name="speed",
                icon_classes=f"bg-[{Theme.SUCCESS_BG}] text-[{Theme.SUCCESS_DARK}]",
            )
            self._kpi_card(
                title="THROTTLED HUBS (>=90%)",
                value=str(busy_hubs),
                subtitle="Auto-rejecting new orders" if busy_hubs else "All hubs accepting orders",
                icon_name="warning" if busy_hubs else "check_circle",
                icon_classes=f"bg-[{Theme.ERROR_BG}] text-[{Theme.ERROR}]"
                if busy_hubs
                else f"bg-[{Theme.SUCCESS_BG}] text-[{Theme.SUCCESS_TEXT}]",
            )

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
                        ).classes(f"text-xs font-mono font-semibold text-[{Theme.TEXT_PRIMARY}]/70")

                    ui.linear_progress(
                        value=ratio,
                        show_value=False,
                        color="negative" if hub.is_busy else "positive",
                    ).classes("w-full rounded-full")

    def _kpi_card(
        self,
        title: str,
        value: str,
        subtitle: str,
        icon_name: str,
        icon_classes: str,
        title_classes: str = f"text-[{Theme.TEXT_PRIMARY}]/70",
        value_classes: str = f"text-[{Theme.TEXT_PRIMARY}]",
        subtitle_classes: str = f"text-[{Theme.TEXT_PRIMARY}]/70",
    ) -> None:
        with ui.column().classes(
            f"h-full bg-[{Theme.INPUT_BG}] p-5 rounded-xl border border-[{Theme.BORDER}] shadow-sm justify-between gap-3"
        ):
            with ui.row().classes("w-full items-start justify-between"):
                ui.label(title).classes(
                    f"text-xs uppercase font-bold tracking-wider {title_classes}"
                )
                with ui.element("div").classes(
                    f"w-8 h-8 rounded-lg flex items-center justify-center {icon_classes}"
                ):
                    ui.icon(icon_name).classes("text-base")
            with ui.column().classes("gap-0.5"):
                ui.label(value).classes(f"text-[40px] font-extrabold tracking-tight {value_classes}")
                ui.label(subtitle).classes(f"text-xs {subtitle_classes}")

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
        dialog = ui.dialog()
        with dialog, ui.card().classes("w-full max-w-md p-0 rounded-xl overflow-hidden"):
            ui.element("div").classes(f"w-full h-1.5 bg-[{Theme.PRIMARY_LIGHT}]")
            with ui.column().classes("p-6 gap-3 w-full"):
                ui.label("IMMUTABLE DAILY CUTOFF AUDIT SLIP").classes(
                    f"text-base font-extrabold text-[{Theme.TEXT_PRIMARY}] uppercase"
                )
                ui.label(f"Snapshot ID: {snapshot.snapshot_id}").classes(
                    f"text-xs font-mono text-[{Theme.TEXT_PRIMARY}]/70"
                )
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
                        ui.label(label).classes(f"text-[{Theme.TEXT_PRIMARY}]/70 font-medium")
                        ui.label(val).classes(f"font-mono font-bold text-[{Theme.TEXT_PRIMARY}]")
                with ui.row().classes("w-full justify-end mt-2"):
                    close_slip_btn = ui.button("Close", on_click=dialog.close).props("outline no-caps").classes(
                        f"text-[{Theme.TEXT_PRIMARY}]/70 border-[{Theme.BORDER}]"
                    )
                    close_slip_btn.props('test-tag=close-snapshot-slip-button')
        dialog.open()

    def _export_current_report(self) -> None:
        ui.notify(
            f"Prepared {self._active_tab} management report export for hub scope '{self._hub_filter}'.",
            type="info",
        )
