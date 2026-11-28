"""NiceGUI dashboard view for UC #16 Management & Financial Reports (author: 524H0006)."""
from __future__ import annotations

from datetime import datetime, timezone

from nicegui import ui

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
        with ui.column().classes("w-full max-w-7xl mx-auto gap-5 py-2"):
            self._build_header()
            self._tabs_container = ui.row().classes(
                "w-full bg-slate-100 p-1.5 rounded-xl items-center gap-1.5 flex-wrap"
            )
            self._build_filter_toolbar()
            self._content_container = ui.column().classes("w-full gap-5")

            self._render_tabs()
            self._render_report_content()

    def _build_header(self) -> None:
        with ui.row().classes("w-full items-start justify-between gap-4 flex-wrap"):
            with ui.column().classes("gap-1"):
                ui.label("MANAGEMENT & FINANCIAL REPORTS").classes(
                    "text-2xl sm:text-3xl font-extrabold text-slate-900 tracking-tight uppercase"
                )
                ui.label(
                    "Operational Analytics, Hub Capacity & Financial Reconciliation"
                ).classes("text-sm text-slate-500")

            ui.button(
                "Export Report",
                icon="download",
                on_click=self._export_current_report,
            ).props("outline no-caps color=grey-8").classes(
                "bg-white rounded-lg font-medium px-4"
            )

    def _build_filter_toolbar(self) -> None:
        hub_reports = self.controller.generate_hub_utilization_report()
        hub_options = {"ALL": f"Hub: All Locations ({len(hub_reports)})"}
        for hub in hub_reports:
            hub_options[hub.hub_id] = f"{hub.hub_id} ({hub.district})"

        with ui.row().classes(
            "w-full bg-white p-3.5 rounded-xl border border-slate-200 shadow-sm "
            "items-center justify-between gap-3 flex-wrap"
        ):
            with ui.row().classes("items-center gap-3 flex-wrap flex-1"):
                ui.input(
                    "Start Date (YYYY-MM-DD)",
                    placeholder="2026-11-01",
                    on_change=lambda e: setattr(self, "_start_date_str", str(e.value or "")),
                ).props("outlined dense clearable").classes("w-48")

                ui.input(
                    "End Date (YYYY-MM-DD)",
                    placeholder="2026-11-30",
                    on_change=lambda e: setattr(self, "_end_date_str", str(e.value or "")),
                ).props("outlined dense clearable").classes("w-48")

                ui.select(
                    options=hub_options,
                    value=self._hub_filter,
                    on_change=self._on_hub_change,
                ).props("outlined dense").classes("w-56")

                self._remitted_input = (
                    ui.number(
                        "Remitted COD Cash (VND)",
                        placeholder="Optional override",
                        min=0,
                        step=1000,
                        on_change=self._on_remitted_change,
                    )
                    .props("outlined dense clearable")
                    .classes("w-52")
                )

            ui.button(
                "Generate Report",
                icon="sync",
                on_click=self._render_report_content,
            ).props("unelevated no-caps color=deep-orange-8").classes(
                "font-semibold px-5 rounded-lg"
            )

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
                if active:
                    btn.props("unelevated no-caps color=deep-orange-8").classes(
                        "font-semibold rounded-lg px-4"
                    )
                else:
                    btn.props("flat no-caps color=grey-8").classes("rounded-lg px-4")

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
                icon_classes="bg-orange-50 text-orange-600",
            )
            self._kpi_card(
                title="SETTLED / REMITTED CASH",
                value=f"{cod_report.remitted_cash_amount:,.0f} ₫",
                subtitle=f"{min(reconciled_pct, 100.0):.1f}% reconciled to ledger",
                icon_name="verified",
                icon_classes="bg-emerald-50 text-emerald-600",
                subtitle_classes="text-emerald-700 font-semibold",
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
                icon_classes="bg-red-50 text-red-600"
                if has_variance
                else "bg-emerald-50 text-emerald-600",
                title_classes="text-red-600" if has_variance else "text-slate-500",
                value_classes="text-red-600" if has_variance else "text-slate-900",
                subtitle_classes="text-red-700 font-semibold"
                if has_variance
                else "text-emerald-700 font-semibold",
            )
            self._kpi_card(
                title="ARCHIVED AUDIT LEDGER",
                value=f"{len(archived_snapshots)} snapshots",
                subtitle="Locked immutable daily cutoffs",
                icon_name="lock",
                icon_classes="bg-slate-100 text-slate-700",
            )

        # COD Settlement Summary by Hub Card
        with ui.column().classes(
            "w-full bg-white rounded-xl border border-slate-200 p-6 shadow-sm gap-4"
        ):
            with ui.row().classes("w-full items-center justify-between gap-3 flex-wrap"):
                with ui.column().classes("gap-0.5"):
                    ui.label("COD SETTLEMENT SUMMARY BY HUB").classes(
                        "text-lg font-extrabold text-slate-900 uppercase tracking-tight"
                    )
                    ui.label(
                        f"Real-time COD audit across {len(hub_reports)} operational dispatch hubs"
                    ).classes("text-xs text-slate-500")

                ui.button(
                    "Run Daily Cutoff Audit (Lock Ledger)",
                    icon="gavel",
                    on_click=self._run_daily_cutoff,
                ).props("unelevated no-caps color=grey-10").classes(
                    "text-xs font-semibold px-4 rounded-lg"
                )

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
                    "w-full bg-slate-50 border border-slate-200/80 p-3.5 rounded-lg gap-2"
                ):
                    with ui.row().classes("w-full items-center justify-between flex-wrap gap-2"):
                        with ui.row().classes("items-center gap-2"):
                            ui.label(f"{hub.hub_id} ({hub.hub_name})").classes(
                                "text-sm font-semibold text-slate-900"
                            )
                            if hub_variance:
                                ui.label(
                                    f"Alert: {hub_cod.variance_amount:,.0f} ₫"
                                ).classes(
                                    "px-2 py-0.5 rounded bg-red-100 border border-red-200 "
                                    "text-red-700 text-xs font-bold uppercase"
                                )
                            elif hub_cod.status == ReconciliationStatus.RECONCILED:
                                ui.label("Balanced").classes(
                                    "px-2 py-0.5 rounded bg-emerald-50 border border-emerald-200 "
                                    "text-emerald-700 text-xs font-bold uppercase"
                                )
                            else:
                                ui.label("No COD Orders").classes(
                                    "px-2 py-0.5 rounded bg-slate-100 border border-slate-200 "
                                    "text-slate-600 text-xs font-semibold uppercase"
                                )
                        ui.label(
                            f"{hub_cod.expected_cod_amount:,.0f} ₫ • "
                            f"Reconciled: {hub_pct * 100:.1f}%"
                        ).classes("text-xs font-medium text-slate-700")

                    ui.linear_progress(
                        value=hub_pct,
                        show_value=False,
                        color="negative" if hub_variance else "positive",
                    ).classes("w-full rounded-full")

        # Immutable Archived COD Reconciliation Ledger Table
        with ui.column().classes(
            "w-full bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden"
        ):
            with ui.column().classes("p-5 border-b border-slate-100 gap-0.5"):
                ui.label("IMMUTABLE DAILY CUTOFF & COD RECONCILIATION LEDGER").classes(
                    "text-lg font-extrabold text-slate-900 uppercase tracking-tight"
                )
                ui.label(
                    "Locked financial snapshots persisted for shift audit compliance"
                ).classes("text-xs text-slate-500")

            if not archived_snapshots:
                with ui.column().classes("w-full items-center py-8 text-slate-500 gap-1"):
                    ui.icon("receipt_long").classes("text-3xl text-slate-300")
                    ui.label(
                        "No locked snapshots yet. Click 'Run Daily Cutoff Audit' to archive one."
                    )
            else:
                with ui.row().classes(
                    "w-full bg-slate-50 border-b border-slate-200 px-4 py-3 text-xs "
                    "font-bold uppercase tracking-wider text-slate-500"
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
                    row_bg = "bg-red-50/30" if is_var else "hover:bg-slate-50"
                    with ui.row().classes(
                        f"w-full px-4 py-3 items-center border-b border-slate-100 {row_bg}"
                    ):
                        ui.label(snap.snapshot_id[:16]).classes(
                            "w-40 font-mono text-xs font-semibold text-slate-900"
                        )
                        ui.label(snap.hub_id or "ALL HUBS").classes(
                            "w-32 text-xs font-semibold text-slate-700"
                        )
                        ui.label(f"{snap.expected_cod_amount:,.0f} ₫").classes(
                            "w-32 text-right font-mono text-xs font-medium"
                        )
                        ui.label(f"{snap.remitted_cash_amount:,.0f} ₫").classes(
                            "w-32 text-right font-mono text-xs text-slate-700"
                        )
                        ui.label(f"{snap.variance_amount:,.0f} ₫").classes(
                            f"w-28 text-right font-mono text-xs font-bold "
                            f"{'text-red-600' if is_var else 'text-slate-600'}"
                        )
                        with ui.row().classes("flex-1 justify-center"):
                            pill_cls = (
                                "bg-red-50 text-red-700 border-red-200"
                                if is_var
                                else "bg-emerald-50 text-emerald-700 border-emerald-200"
                            )
                            ui.label(snap.status.value).classes(
                                f"px-2.5 py-0.5 rounded-full border text-xs font-semibold {pill_cls}"
                            )
                        with ui.row().classes("w-28 justify-end"):
                            ui.button(
                                "View Slip",
                                icon="visibility",
                                on_click=lambda s=snap: self._open_snapshot_slip_dialog(s),
                            ).props("outline dense no-caps").classes(
                                "text-xs text-slate-700 border-slate-300 rounded-lg px-2"
                            )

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
                icon_classes="bg-orange-50 text-orange-600",
            )
            self._kpi_card(
                title="GROSS FOOD SUBTOTAL",
                value=f"{report.gross_food_subtotal:,.0f} ₫",
                subtitle=f"Delivery fees: {report.total_delivery_fees:,.0f} ₫",
                icon_name="restaurant",
                icon_classes="bg-sky-50 text-sky-700",
            )
            self._kpi_card(
                title="VOUCHER DISCOUNTS",
                value=f"{report.total_voucher_discounts:,.0f} ₫",
                subtitle="Food-subtotal promos (A-03)",
                icon_name="local_offer",
                icon_classes="bg-emerald-50 text-emerald-600",
            )
            self._kpi_card(
                title="CANCELLATION / FAILURE RATE",
                value=f"{cancel_rate:.2f}%",
                subtitle=f"{report.cancelled_or_failed_orders} of {report.total_orders} submitted",
                icon_name="cancel",
                icon_classes="bg-red-50 text-red-600"
                if cancel_rate > 0
                else "bg-slate-100 text-slate-600",
            )

        with ui.row().classes("w-full grid grid-cols-1 lg:grid-cols-2 gap-4"):
            with ui.column().classes(
                "bg-white rounded-xl border border-slate-200 p-6 shadow-sm gap-4"
            ):
                ui.label("REVENUE BY VIRTUAL BRAND").classes(
                    "text-base font-extrabold text-slate-900 uppercase"
                )
                if not report.revenue_by_brand:
                    ui.label("No submitted brand revenue in selected range.").classes(
                        "text-sm text-slate-500"
                    )
                else:
                    max_rev = max(float(v) for v in report.revenue_by_brand.values()) or 1.0
                    for brand_label, amount in sorted(
                        report.revenue_by_brand.items(), key=lambda kv: kv[1], reverse=True
                    ):
                        with ui.column().classes("w-full gap-1"):
                            with ui.row().classes("w-full justify-between text-sm"):
                                ui.label(brand_label).classes("font-semibold text-slate-800")
                                ui.label(f"{amount:,.0f} ₫").classes(
                                    "font-mono font-bold text-slate-900"
                                )
                            ui.linear_progress(
                                value=float(amount) / max_rev,
                                show_value=False,
                                color="orange",
                            ).classes("w-full rounded-full")

            with ui.column().classes(
                "bg-white rounded-xl border border-slate-200 p-6 shadow-sm gap-4"
            ):
                ui.label("TOP SELLING MENU ITEMS").classes(
                    "text-base font-extrabold text-slate-900 uppercase"
                )
                if not report.quantity_by_item:
                    ui.label("No item sales recorded in selected range.").classes(
                        "text-sm text-slate-500"
                    )
                else:
                    for item_name, qty in sorted(
                        report.quantity_by_item.items(), key=lambda kv: kv[1], reverse=True
                    ):
                        with ui.row().classes(
                            "w-full items-center justify-between py-2 border-b border-slate-100"
                        ):
                            ui.label(item_name).classes("text-sm font-medium text-slate-800")
                            ui.label(f"{qty} units").classes(
                                "px-2.5 py-0.5 rounded-full bg-slate-100 text-slate-800 "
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
                icon_classes="bg-sky-50 text-sky-700",
            )
            self._kpi_card(
                title="ACTIVE KITCHEN ORDERS",
                value=str(total_active),
                subtitle="Live orders currently in queue",
                icon_name="soup_kitchen",
                icon_classes="bg-orange-50 text-orange-600",
            )
            self._kpi_card(
                title="TOTAL CAPACITY SLOTS",
                value=str(total_capacity),
                subtitle="90% BUSY throttle threshold",
                icon_name="speed",
                icon_classes="bg-emerald-50 text-emerald-600",
            )
            self._kpi_card(
                title="THROTTLED HUBS (>=90%)",
                value=str(busy_hubs),
                subtitle="Auto-rejecting new orders" if busy_hubs else "All hubs accepting orders",
                icon_name="warning" if busy_hubs else "check_circle",
                icon_classes="bg-red-50 text-red-600"
                if busy_hubs
                else "bg-emerald-50 text-emerald-600",
            )

        with ui.column().classes(
            "w-full bg-white rounded-xl border border-slate-200 p-6 shadow-sm gap-4"
        ):
            ui.label("LIVE HUB CAPACITY UTILIZATION & THROTTLE MONITOR").classes(
                "text-lg font-extrabold text-slate-900 uppercase tracking-tight"
            )
            for hub in hub_reports:
                ratio = max(0.0, min(1.0, float(hub.utilization_percent) / 100.0))
                with ui.column().classes(
                    "w-full bg-slate-50 border border-slate-200 p-4 rounded-lg gap-2"
                ):
                    with ui.row().classes("w-full items-center justify-between flex-wrap gap-2"):
                        with ui.row().classes("items-center gap-2"):
                            ui.label(f"{hub.hub_id} — {hub.hub_name} ({hub.district})").classes(
                                "text-sm font-bold text-slate-900"
                            )
                            if hub.is_busy:
                                ui.label("BUSY (>=90%)").classes(
                                    "px-2 py-0.5 rounded bg-red-100 border border-red-200 "
                                    "text-red-700 text-xs font-bold uppercase"
                                )
                            else:
                                ui.label("NORMAL").classes(
                                    "px-2 py-0.5 rounded bg-emerald-50 border border-emerald-200 "
                                    "text-emerald-700 text-xs font-bold uppercase"
                                )
                        ui.label(
                            f"Active: {hub.active_orders}/{hub.max_capacity} "
                            f"({hub.utilization_percent:.1f}%) • Period Orders: {hub.period_order_count}"
                        ).classes("text-xs font-mono font-semibold text-slate-700")

                    ui.linear_progress(
                        value=ratio,
                        show_value=False,
                        color="negative" if hub.is_busy else "primary",
                    ).classes("w-full rounded-full")

    def _kpi_card(
        self,
        title: str,
        value: str,
        subtitle: str,
        icon_name: str,
        icon_classes: str,
        title_classes: str = "text-slate-500",
        value_classes: str = "text-slate-900",
        subtitle_classes: str = "text-slate-500",
    ) -> None:
        with ui.column().classes(
            "h-full bg-white p-5 rounded-xl border border-slate-200 shadow-sm justify-between gap-3"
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
                ui.label(value).classes(f"text-2xl font-extrabold tracking-tight {value_classes}")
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
            ui.element("div").classes("w-full h-1.5 bg-slate-900")
            with ui.column().classes("p-6 gap-3 w-full"):
                ui.label("IMMUTABLE DAILY CUTOFF AUDIT SLIP").classes(
                    "text-base font-extrabold text-slate-900 uppercase"
                )
                ui.label(f"Snapshot ID: {snapshot.snapshot_id}").classes(
                    "text-xs font-mono text-slate-600"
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
                        ui.label(label).classes("text-slate-500 font-medium")
                        ui.label(val).classes("font-mono font-bold text-slate-900")
                with ui.row().classes("w-full justify-end mt-2"):
                    ui.button("Close", on_click=dialog.close).props("outline no-caps")
        dialog.open()

    def _export_current_report(self) -> None:
        ui.notify(
            f"Prepared {self._active_tab} management report export for hub scope '{self._hub_filter}'.",
            type="info",
        )
