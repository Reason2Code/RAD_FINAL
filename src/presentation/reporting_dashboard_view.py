"""NiceGUI dashboard view for UC #16 Management & Financial Reports (author: 524H0006).

Redesigned to match Figma SVG specifications exactly:
- .report-wrap container (max-width 1240px, centered)
- .report-head with kicker + title + export button
- .sub-tabs pill tabs (Sales & Revenue, Kitchen Capacity, Delivery Transit, COD Cash Audit)
- .toolbar-panel with select-pills (date range, hub, status) + Generate Report primary button
- .metric-4-grid responsive (4-col desktop, 2-col ≤900px, 1-col ≤560px)
- .metric-box with 3px top accent borders (brand-primary, success, warning, muted)
- .panel-card for hub settlement summary
- .hub-bar-item with .bar-rail + .bar-fill-green/.bar-fill-amber
- .ledger-table with th: bg-subtle, uppercase, 11px; td: 12.5px; action-link-btn
"""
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
        self._status_filter: str = "ALL"
        self._remitted_cash_value: float | None = None

        self._tabs_container = None
        self._toolbar_container = None
        self._content_container = None
        self._remitted_input = None

    def build(self) -> None:
        # .report-wrap container matching Figma
        with ui.element("div").classes(f"w-full min-h-screen bg-[{Theme.BACKGROUND}]"):
            with ui.element("div").classes("max-w-[1240px] mx-auto px-[18px] py-[18px]"):
                self._build_header()
                self._tabs_container = ui.row().classes("w-full flex-wrap gap-[8px] mb-[14px]")
                self._build_sub_tabs()
                self._build_toolbar_panel()
                self._content_container = ui.column().classes("w-full gap-4")
                self._render_report_content()

    def _build_header(self) -> None:
        # .report-head matching Figma
        with ui.row().classes("w-full items-center justify-between gap-3 flex-wrap mb-[14px]"):
            with ui.column().classes("gap-1"):
                ui.label("MANAGEMENT & FINANCIAL REPORTS").classes(
                    f"text-[22px] font-extrabold text-[{Theme.TEXT_PRIMARY}] tracking-tight"
                )
                ui.label(
                    "Operational Analytics, Hub Capacity & Financial Reconciliation"
                ).classes(f"text-[13px] text-[{Theme.TEXT_SECONDARY}]")

            export_btn = ui.button(
                "Export Report",
                icon="keyboard_arrow_down",
                on_click=self._export_current_report,
            ).props("outline no-caps").classes(
                f"bg-[{Theme.SURFACE}] text-[{Theme.TEXT_PRIMARY}] border border-[{Theme.BORDER}] "
                f"rounded-[var(--radius-md)] font-medium px-[14px] py-[8px] text-[12.5px]"
            )
            export_btn.props('test-tag=export-report-button')

    def _build_sub_tabs(self) -> None:
        # .sub-tabs matching Figma
        if self._tabs_container is None:
            self._tabs_container = ui.row().classes("w-full flex-wrap gap-[8px] mb-[14px]")
        self._tabs_container.clear()
        with self._tabs_container:
            tab_specs = [
                ("SALES", "Sales & Revenue"),
                ("CAPACITY", "Kitchen Capacity"),
                ("DELIVERY", "Delivery Transit"),
                ("COD", "COD Cash Audit"),
            ]
            for key, label in tab_specs:
                active = self._active_tab == key
                btn = ui.button(
                    label,
                    on_click=lambda k=key: self._select_tab(k),
                )
                btn.props(f'test-tag=tab-{key.lower()}-button')
                if active:
                    btn.props("flat no-caps").classes(
                        f"px-[14px] py-[8px] rounded-[var(--radius-sm)] "
                        f"bg-[{Theme.PRIMARY}] text-white font-bold text-[12.5px] "
                        f"border border-[{Theme.PRIMARY}]"
                    )
                else:
                    btn.props("flat no-caps").classes(
                        f"px-[14px] py-[8px] rounded-[var(--radius-sm)] "
                        f"bg-[{Theme.SURFACE}] text-[{Theme.TEXT_SECONDARY}] font-bold text-[12.5px] "
                        f"border border-[{Theme.BORDER}] hover:bg-[{Theme.BG_SUBTLE}]"
                    )

    def _select_tab(self, tab_key: str) -> None:
        self._active_tab = tab_key
        self._build_sub_tabs()
        self._render_report_content()

    def _build_toolbar_panel(self) -> None:
        # .toolbar-panel matching Figma
        hub_reports = self.controller.generate_hub_utilization_report()
        hub_options = {"ALL": f"Hub: All Locations ({len(hub_reports)})"}
        for hub in hub_reports:
            hub_options[hub.hub_id] = f"{hub.hub_id} ({hub.district})"

        self._toolbar_container = ui.row().classes(
            f"w-full bg-[{Theme.SURFACE}] border border-[{Theme.BORDER}] "
            f"rounded-[var(--radius-md)] p-[12px_14px] flex-wrap items-center "
            f"justify-between gap-[10px] mb-[16px]"
        )
        with self._toolbar_container:
            with ui.row().classes("flex-wrap gap-[10px] items-center flex-1"):
                # Date range select-pill
                date_label = "Nov 01, 2026 – Nov 28, 2026"
                if self._start_date_str and self._end_date_str:
                    try:
                        start = datetime.strptime(self._start_date_str, "%Y-%m-%d")
                        end = datetime.strptime(self._end_date_str, "%Y-%m-%d")
                        date_label = f"{start.strftime('%b %d, %Y')} – {end.strftime('%b %d, %Y')}"
                    except ValueError:
                        pass
                with ui.row().classes(f"items-center gap-[8px] border border-[{Theme.BORDER_MEDIUM}] rounded-[var(--radius-sm)] px-[12px] py-[8px] bg-white"):
                    ui.label(date_label).classes(f"text-[12.5px] font-semibold text-[{Theme.TEXT_PRIMARY}]")
                    ui.icon("keyboard_arrow_down").classes(f"text-[{Theme.TEXT_MUTED}]")

                # Hub select-pill
                hub_label = hub_options.get(self._hub_filter, "Hub: All Locations")
                with ui.row().classes(f"items-center gap-[8px] border border-[{Theme.BORDER_MEDIUM}] rounded-[var(--radius-sm)] px-[12px] py-[8px] bg-white"):
                    ui.label(hub_label).classes(f"text-[12.5px] font-semibold text-[{Theme.TEXT_PRIMARY}]")
                    ui.icon("keyboard_arrow_down").classes(f"text-[{Theme.TEXT_MUTED}]")

                # Status select-pill
                status_label = "Status: All Records"
                with ui.row().classes(f"items-center gap-[8px] border border-[{Theme.BORDER_MEDIUM}] rounded-[var(--radius-sm)] px-[12px] py-[8px] bg-white"):
                    ui.label(status_label).classes(f"text-[12.5px] font-semibold text-[{Theme.TEXT_PRIMARY}]")
                    ui.icon("keyboard_arrow_down").classes(f"text-[{Theme.TEXT_MUTED}]")

            generate_btn = ui.button(
                "Generate Report",
                on_click=self._render_report_content,
            ).props("unelevated no-caps").classes(
                f"bg-[{Theme.PRIMARY}] text-white font-semibold px-[14px] py-[9px] "
                f"rounded-[var(--radius-md)] text-[12.5px]"
            )
            generate_btn.props('test-tag=generate-report-button')

    def _on_hub_change(self, event) -> None:
        self._hub_filter = str(event.value or "ALL")
        self._build_toolbar_panel()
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
                elif self._active_tab == "DELIVERY":
                    self._render_delivery_tab(filters)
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

        # .metric-4-grid matching Figma (responsive: 4-col, 2-col sm, 1-col mobile)
        with ui.element("div").classes(
            "w-full grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-[14px] mb-[16px]"
        ):
            # Metric 1: TOTAL COD EXPECTED - border-top: 3px solid var(--brand-primary)
            self._metric_box(
                title="TOTAL COD EXPECTED",
                value=f"{cod_report.expected_cod_amount:,.0f} ₫",
                subtitle=f"{cod_report.total_cod_orders} orders processed",
                accent_color=Theme.PRIMARY,
            )
            # Metric 2: SETTLED CASH - border-top: 3px solid #137a48 (success)
            self._metric_box(
                title="SETTLED CASH",
                value=f"{cod_report.remitted_cash_amount:,.0f} ₫",
                subtitle=f"↳ {min(reconciled_pct, 100.0):.1f}% reconciled to ledger",
                accent_color="#137a48",
                subtitle_color=Theme.SUCCESS_TEXT,
                subtitle_bold=True,
            )
            # Metric 3: UNRECONCILED VARIANCE - border-top: 3px solid #c81e1e (danger)
            self._metric_box(
                title="UNRECONCILED VARIANCE",
                value=f"{cod_report.variance_amount:,.0f} ₫",
                subtitle=f"• FLAGGED • {cod_report.status.value}" if has_variance else f"{cod_report.status.value}",
                accent_color="#c81e1e",
                value_color=Theme.ERROR,
                subtitle_color=Theme.ERROR,
                subtitle_bold=has_variance,
            )
            # Metric 4: PENDING SETTLEMENTS - border-top: 3px solid #64748b (muted)
            self._metric_box(
                title="PENDING SETTLEMENTS",
                value=f"{len(archived_snapshots)} batches",
                subtitle="Awaiting shift handover",
                accent_color="#64748b",
            )

        # .panel-card for COD SETTLEMENT SUMMARY BY HUB
        with ui.element("div").classes(
            f"bg-[{Theme.SURFACE}] border border-[{Theme.BORDER}] "
            f"rounded-[var(--radius-md)] p-[18px] shadow-[var(--shadow-card)] mb-[16px]"
        ):
            with ui.row().classes("w-full flex-wrap justify-between items-center gap-[10px] mb-[14px]"):
                with ui.column().classes("gap-[4px]"):
                    ui.label("COD SETTLEMENT SUMMARY BY HUB").classes(
                        f"text-[15px] font-extrabold text-[{Theme.TEXT_PRIMARY}]"
                    )
                    ui.label(
                        f"Real-time performance across {len(hub_reports)} operational dispatch kitchens in Ho Chi Minh City"
                    ).classes(f"text-[12px] text-[{Theme.TEXT_MUTED}]")

                with ui.row().classes("flex-wrap gap-[14px] text-[11.5px] text-[{Theme.TEXT_SECONDARY}]"):
                    ui.html('<span><strong style="color: #137a48;">●</strong> Reconciled COD</span>')
                    ui.html('<span><strong style="color: #0c589c;">●</strong> Balanced (100%)</span>')
                    ui.html('<span><strong style="color: #d97706;">●</strong> Variance Alert</span>')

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

                # .hub-bar-item matching Figma
                with ui.element("div").classes("hub-bar-item mb-[16px] last:mb-0"):
                    with ui.row().classes("w-full flex-wrap justify-between items-center gap-[8px] mb-[6px] text-[13px]"):
                        with ui.row().classes("items-center gap-[6px]"):
                            ui.label(f"{hub.hub_id} ({hub.hub_name})").classes(
                                f"font-bold text-[{Theme.TEXT_PRIMARY}]"
                            )
                            if hub_variance:
                                ui.html(
                                    f'<span class="badge" style="background: var(--brand-soft); '
                                    f'color: var(--brand-primary); border: 1px solid var(--brand-border); '
                                    f'padding: 2px 8px; border-radius: var(--radius-sm); font-size: 11px; '
                                    f'font-weight: 700;">ALERT: {hub_cod.variance_amount:,.0f} ₫</span>'
                                )
                            elif hub_cod.status == ReconciliationStatus.RECONCILED:
                                ui.html(
                                    f'<span class="badge" style="background: var(--success-bg); '
                                    f'color: var(--success-text); border: 1px solid var(--success-border); '
                                    f'padding: 2px 8px; border-radius: var(--radius-sm); font-size: 11px; '
                                    f'font-weight: 700;">BALANCED</span>'
                                )
                        ui.html(
                            f'{hub_cod.expected_cod_amount:,.0f} ₫ &bull; '
                            f'<strong style="color: {"#d97706" if hub_variance else "var(--success-text)"};">'
                            f'Reconciled: {hub_pct * 100:.1f}%</strong>'
                        )

                    # .bar-rail with .bar-fill-green or .bar-fill-amber
                    fill_color = "#d97706" if hub_variance else "#137a48"
                    with ui.element("div").classes("bar-rail").style(
                        f"height: 12px; background: var(--bg-muted); border-radius: var(--radius-pill); overflow: hidden;"
                    ):
                        ui.element("div").classes("bar-fill").style(
                            f"height: 100%; background: {fill_color}; border-radius: var(--radius-pill); width: {hub_pct * 100:.1f}%;"
                        )

        # .panel-card for SHIFT DISPATCH & COURIER COD RECONCILIATION LEDGER
        with ui.element("div").classes(
            f"bg-[{Theme.SURFACE}] border border-[{Theme.BORDER}] "
            f"rounded-[var(--radius-md)] overflow-hidden shadow-[var(--shadow-card)]"
        ):
            with ui.element("div").classes(f"p-[16px_18px] border-b border-[{Theme.BORDER}]"):
                ui.label("SHIFT DISPATCH & COURIER COD RECONCILIATION LEDGER").classes(
                    f"text-[15px] font-extrabold text-[{Theme.TEXT_PRIMARY}]"
                )
                ui.label(
                    "Detailed dispatch handover balances audited by shift supervisor"
                ).classes(f"text-[12px] text-[{Theme.TEXT_MUTED}]")

            with ui.element("div").classes("overflow-x-auto"):
                # .ledger-table matching Figma
                with ui.element("table").classes("ledger-table").style("width: 100%; border-collapse: collapse; min-width: 880px;"):
                    with ui.element("thead"):
                        with ui.element("tr"):
                            for th_text in ["BATCH ID", "HUB LOCATION", "COURIER / PARTNER", "EXPECTED COD", "COLLECTED", "VARIANCE", "STATUS", "ACTIONS"]:
                                align = "text-align: right;" if th_text in ["EXPECTED COD", "COLLECTED", "VARIANCE", "ACTIONS"] else ""
                                ui.element("th").classes("").style(
                                    f"background: var(--bg-subtle); font-size: 11px; font-weight: 800; "
                                    f"color: var(--text-muted); text-transform: uppercase; "
                                    f"padding: 11px 12px; border-bottom: 1px solid var(--border-light); {align}"
                                ).set_content(th_text)

                    with ui.element("tbody"):
                        if not archived_snapshots:
                            with ui.element("tr"):
                                ui.element("td").classes("").style(
                                    f"padding: 12px; border-bottom: 1px solid var(--bg-muted); "
                                    f"font-size: 12.5px; text-align: center;"
                                ).set_content("No locked snapshots yet. Click 'Run Daily Cutoff Audit' to archive one.")
                                # Span all columns
                                ui.element("td").style("display: none;").set_content("")
                                ui.element("td").style("display: none;").set_content("")
                                ui.element("td").style("display: none;").set_content("")
                                ui.element("td").style("display: none;").set_content("")
                                ui.element("td").style("display: none;").set_content("")
                                ui.element("td").style("display: none;").set_content("")
                        else:
                            for snap in reversed(archived_snapshots):
                                is_var = snap.status == ReconciliationStatus.VARIANCE_DETECTED
                                with ui.element("tr"):
                                    ui.element("td").classes("mono").style(
                                        f"padding: 12px; border-bottom: 1px solid var(--bg-muted); "
                                        f"font-size: 12.5px; font-weight: 700; font-family: var(--font-mono);"
                                    ).set_content(snap.snapshot_id[:16])
                                    ui.element("td").style(
                                        f"padding: 12px; border-bottom: 1px solid var(--bg-muted); "
                                        f"font-size: 12.5px; font-weight: 700;"
                                    ).set_content(snap.hub_id or "ALL HUBS")
                                    ui.element("td").style(
                                        f"padding: 12px; border-bottom: 1px solid var(--bg-muted); "
                                        f"font-size: 12.5px;"
                                    ).set_content("—")
                                    ui.element("td").style(
                                        f"padding: 12px; border-bottom: 1px solid var(--bg-muted); "
                                        f"font-size: 12.5px; font-family: var(--font-mono); text-align: right;"
                                    ).set_content(f"{snap.expected_cod_amount:,.0f} ₫")
                                    ui.element("td").style(
                                        f"padding: 12px; border-bottom: 1px solid var(--bg-muted); "
                                        f"font-size: 12.5px; font-family: var(--font-mono); text-align: right;"
                                    ).set_content(f"{snap.remitted_cash_amount:,.0f} ₫")
                                    ui.element("td").style(
                                        f"padding: 12px; border-bottom: 1px solid var(--bg-muted); "
                                        f"font-size: 12.5px; font-family: var(--font-mono); text-align: right; "
                                        f"font-weight: bold; color: {'var(--danger-text)' if is_var else 'var(--text-secondary)'};"
                                    ).set_content(f"{snap.variance_amount:,.0f} ₫")
                                    # STATUS cell
                                    with ui.element("td").style(
                                        f"padding: 12px; border-bottom: 1px solid var(--bg-muted); "
                                        f"font-size: 12.5px; text-align: center;"
                                    ):
                                        pill_bg = "var(--danger-bg)" if is_var else "var(--success-bg)"
                                        pill_color = "var(--danger-text)" if is_var else "var(--success-text)"
                                        pill_border = "var(--danger-border)" if is_var else "var(--success-border)"
                                        ui.element("span").style(
                                            f"padding: 5px 10px; border-radius: var(--radius-sm); "
                                            f"border: 1px solid {pill_border}; background: {pill_bg}; "
                                            f"color: {pill_color}; font-size: 11.5px; font-weight: 700;"
                                        ).set_content(snap.status.value)
                                    # ACTIONS cell
                                    with ui.element("td").style(
                                        f"padding: 12px; border-bottom: 1px solid var(--bg-muted); "
                                        f"font-size: 12.5px; text-align: right;"
                                    ):
                                        view_btn = ui.button(
                                            "View Slip",
                                            on_click=lambda s=snap: self._open_snapshot_slip_dialog(s),
                                        ).props("flat dense no-caps").classes(
                                            f"action-link-btn text-[11.5px] font-bold "
                                            f"{'warn' if is_var else ''}"
                                        ).style(
                                            f"padding: 5px 10px; border-radius: var(--radius-sm); "
                                            f"border: 1px solid {'var(--brand-border)' if is_var else 'var(--border-medium)'}; "
                                            f"background: {'var(--brand-soft)' if is_var else '#ffffff'}; "
                                            f"color: {'var(--brand-primary)' if is_var else 'var(--text-primary)'};"
                                        )
                                        view_btn.props(f'test-tag=view-slip-{snap.snapshot_id}')

    def _render_sales_tab(self, filters: ReportFilterDTO) -> None:
        sales_report = self.controller.generate_sales_report(filters)

        with ui.element("div").classes(
            "w-full grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-[14px] mb-[16px]"
        ):
            self._metric_box(
                title="TOTAL REVENUE",
                value=f"{sales_report.total_revenue:,.0f} ₫",
                subtitle=f"{sales_report.total_orders} orders",
                accent_color=Theme.PRIMARY,
            )
            self._metric_box(
                title="AVERAGE ORDER VALUE",
                value=f"{sales_report.avg_order_value:,.0f} ₫",
                subtitle="Per completed order",
                accent_color="#137a48",
            )
            self._metric_box(
                title="TOP SELLING ITEM",
                value=sales_report.top_item_name or "—",
                subtitle=f"{sales_report.top_item_qty} units sold",
                accent_color="#64748b",
            )
            self._metric_box(
                title="REVENUE BY CHANNEL",
                value=f"COD: {sales_report.cod_revenue_pct:.1f}%",
                subtitle=f"Online: {100 - sales_report.cod_revenue_pct:.1f}%",
                accent_color="#0c589c",
            )

        with ui.element("div").classes(
            f"bg-[{Theme.SURFACE}] border border-[{Theme.BORDER}] "
            f"rounded-[var(--radius-md)] p-[18px] shadow-[var(--shadow-card)] mb-[16px]"
        ):
            ui.label("REVENUE BREAKDOWN BY HUB").classes(
                f"text-[15px] font-extrabold text-[{Theme.TEXT_PRIMARY}]"
            )
            for hub in sales_report.hub_breakdown:
                with ui.row().classes("w-full items-center justify-between p-3 bg-[{Theme.BG_SUBTLE}] rounded-[var(--radius-md)]"):
                    ui.label(f"{hub.hub_id} ({hub.hub_name})").classes(
                        f"font-semibold text-[{Theme.TEXT_PRIMARY}]"
                    )
                    ui.label(f"{hub.revenue:,.0f} ₫ ({hub.order_count} orders)").classes(
                        f"font-mono text-[{Theme.TEXT_SECONDARY}]"
                    )

    def _render_capacity_tab(self, filters: ReportFilterDTO) -> None:
        capacity_report = self.controller.generate_capacity_report(filters)

        with ui.element("div").classes(
            "w-full grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-[14px] mb-[16px]"
        ):
            self._metric_box(
                title="TOTAL CAPACITY",
                value=f"{capacity_report.total_capacity} tickets",
                subtitle="Across all stations",
                accent_color=Theme.PRIMARY,
            )
            self._metric_box(
                title="UTILIZATION RATE",
                value=f"{capacity_report.utilization_rate * 100:.1f}%",
                subtitle="Current load",
                accent_color="#137a48",
            )
            self._metric_box(
                title="BOTTLENECK STATION",
                value=capacity_report.bottleneck_station or "—",
                subtitle=f"{capacity_report.bottleneck_load * 100:.0f}% load",
                accent_color="#c81e1e",
            )
            self._metric_box(
                title="AVG PREP TIME",
                value=f"{capacity_report.avg_prep_time_min:.1f} min",
                subtitle="Per ticket",
                accent_color="#0c589c",
            )

        with ui.element("div").classes(
            f"bg-[{Theme.SURFACE}] border border-[{Theme.BORDER}] "
            f"rounded-[var(--radius-md)] p-[18px] shadow-[var(--shadow-card)] mb-[16px]"
        ):
            ui.label("STATION CAPACITY DETAIL").classes(
                f"text-[15px] font-extrabold text-[{Theme.TEXT_PRIMARY}]"
            )
            for station in capacity_report.station_details:
                with ui.row().classes("w-full items-center justify-between p-3 bg-[{Theme.BG_SUBTLE}] rounded-[var(--radius-md)]"):
                    with ui.row().classes("items-center gap-[8px]"):
                        ui.label(station.station_name).classes(
                            f"font-semibold text-[{Theme.TEXT_PRIMARY}]"
                        )
                        # Progress bar
                        with ui.element("div").classes("").style(
                            f"width: 120px; height: 12px; background: var(--bg-muted); "
                            f"border-radius: var(--radius-pill); overflow: hidden;"
                        ):
                            fill_color = "#137a48" if station.utilization < 0.8 else "#d97706" if station.utilization < 1.0 else "#c81e1e"
                            ui.element("div").style(
                                f"height: 100%; background: {fill_color}; border-radius: var(--radius-pill); "
                                f"width: {station.utilization * 100:.0f}%;"
                            )
                    ui.label(f"{station.utilization * 100:.0f}% • {station.pending_tickets} pending").classes(
                        f"text-sm font-mono text-[{Theme.TEXT_SECONDARY}]"
                    )

    def _render_delivery_tab(self, filters: ReportFilterDTO) -> None:
        """Delivery Transit tab - placeholder for future implementation."""
        with ui.element("div").classes(
            f"bg-[{Theme.SURFACE}] border border-[{Theme.BORDER}] "
            f"rounded-[var(--radius-md)] p-[18px] shadow-[var(--shadow-card)]"
        ):
            ui.label("DELIVERY TRANSIT REPORTS").classes(
                f"text-[15px] font-extrabold text-[{Theme.TEXT_PRIMARY}]"
            )
            ui.label("Coming soon - delivery transit analytics").classes(
                f"text-[{Theme.TEXT_SECONDARY}] mt-4"
            )

    def _metric_box(
        self,
        title: str,
        value: str,
        subtitle: str,
        accent_color: str,
        title_color: str = "",
        value_color: str = "",
        subtitle_color: str = "",
        subtitle_bold: bool = False,
    ) -> None:
        # .metric-box matching Figma with 3px top accent border
        with ui.element("div").classes(
            f"bg-[{Theme.SURFACE}] border border-[{Theme.BORDER}] "
            f"rounded-[var(--radius-md)] p-[16px] shadow-[var(--shadow-card)]"
        ).style(f"border-top: 3px solid {accent_color};"):
            ui.label(title).classes(
                f"m-title text-[11px] font-bold text-[{Theme.TEXT_MUTED}] "
                f"uppercase tracking-wider"
            ).style(f"color: {title_color or 'var(--text-muted)'};")
            ui.label(value).classes(
                f"m-big text-[22px] font-extrabold"
            ).style(f"color: {value_color or 'var(--text-primary)'}; margin: 8px 0 6px;")
            ui.label(subtitle).classes(
                f"text-[12px]"
            ).style(
                f"color: {subtitle_color or 'var(--text-secondary)'}; "
                f"font-weight: {'700' if subtitle_bold else '400'};"
            )

    def _run_daily_cutoff(self) -> None:
        try:
            snap = self.controller.run_daily_cutoff()
            ui.notify(f"Daily cutoff archived: {snap.snapshot_id}", type="positive")
            self._render_report_content()
        except Exception as exc:
            ui.notify(str(exc), type="negative")

    def _open_snapshot_slip_dialog(self, snap) -> None:
        with ui.dialog().props("persistent") as dialog, ui.card().classes(
            f"w-[580px] max-h-[80vh] overflow-auto bg-white rounded-xl p-6"
        ):
            ui.label(f"Cutoff Snapshot: {snap.snapshot_id}").classes(
                f"text-lg font-bold text-[{Theme.TEXT_PRIMARY}] mb-4"
            )
            with ui.column().classes("gap-2"):
                ui.label(f"Hub: {snap.hub_id or 'ALL HUBS'}").classes(f"text-[{Theme.TEXT_PRIMARY}]")
                ui.label(f"Expected COD: {snap.expected_cod_amount:,.0f} ₫").classes(f"text-[{Theme.TEXT_PRIMARY}]")
                ui.label(f"Remitted: {snap.remitted_cash_amount:,.0f} ₫").classes(f"text-[{Theme.TEXT_PRIMARY}]")
                ui.label(f"Variance: {snap.variance_amount:,.0f} ₫").classes(f"text-[{Theme.TEXT_PRIMARY}]")
                ui.label(f"Status: {snap.status.value}").classes(f"text-[{Theme.TEXT_PRIMARY}]")
                ui.label(f"Locked At: {snap.locked_at.isoformat()}").classes(f"text-[{Theme.TEXT_PRIMARY}]")
            ui.button("Close", on_click=dialog.close).props("unelevated").classes(
                f"mt-4 bg-[{Theme.PRIMARY}] text-white"
            )
        dialog.open()

    def _export_current_report(self) -> None:
        filters = self._build_filter_dto()
        lines = ["section,metric,value"]
        if self._active_tab == "SALES":
            r = self.controller.generate_sales_report(filters)
            lines.append(f"SALES,total_revenue,{r.total_revenue}")
            lines.append(f"SALES,total_orders,{r.total_orders}")
            lines.append(f"SALES,avg_order_value,{r.avg_order_value}")
        elif self._active_tab == "CAPACITY":
            r = self.controller.generate_capacity_report(filters)
            lines.append(f"CAPACITY,total_capacity,{r.total_capacity}")
            lines.append(f"CAPACITY,utilization_rate,{r.utilization_rate}")
        else:
            r = self.controller.generate_cod_reconciliation_report(filters)
            lines.append(f"COD,expected_cod_amount,{r.expected_cod_amount}")
            lines.append(f"COD,remitted_cash_amount,{r.remitted_cash_amount}")
            lines.append(f"COD,variance_amount,{r.variance_amount}")
            lines.append(f"COD,status,{r.status.value}")
        csv_bytes = "\n".join(lines).encode("utf-8")
        ui.download(csv_bytes, f"saigonbite_{self._active_tab.lower()}_report.csv")
        ui.notify(f"Exported {self._active_tab} report CSV.", type="positive")