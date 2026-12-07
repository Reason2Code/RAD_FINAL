"""NiceGUI mobile view for UC #10 Shipper Delivery & COD (author: 524H0023).

Redesigned to match Figma SVG specifications:
- Mobile portrait canvas (414×1067)
- Top Balance Card (358×92, rx=12) with green status indicator
- Search/Filter bar (326×30, rx=8, #F0F3FF @60%)
- Job List Container (358×570, rx=12) with 6px #A33900 top accent
- Status chips: Pending (#FFDBCE@40%), In Transit (#E7EEFF), Completed (#6FFBBE)
- Bottom Nav Bar (326×32, rx=8, #F0F3FF)
- Primary CTA (326×56, rx=8, #A33900), Secondary CTA (326×44, rx=12, #F0F3FF)
- In Transit screen: Map area (340×340, rx=12, #263143), Timer, Dual CTAs
- Confirm Pickup: Top nav, Order status card, Map, Timer, Dual CTAs, Bottom blur bar
- Shift Cash Ledger: Balance card, Summary cards with progress, Transaction list, Circular timer, End Shift CTA, Bottom blur bar
"""
from __future__ import annotations

from nicegui import ui

from ..controllers.delivery_controller import ShipperDeliveryController
from .components.ui_components import Theme


# ─── Design Token Classes (mapped to Theme) ───
BG_PRIMARY = f"bg-[{Theme.BACKGROUND}]"
BG_CARD = f"bg-[{Theme.SURFACE}]"
BG_FILTER = f"bg-[{Theme.INPUT_BG}]/60"
BG_SECONDARY = f"bg-[{Theme.BG_SECONDARY_LIGHT}]"
BG_TERTIARY = f"bg-[{Theme.BG_TERTIARY_LIGHT}]"
BG_QUATERNARY = f"bg-[{Theme.BG_QUATERNARY_LIGHT}]"
BRAND_PRIMARY = f"bg-[{Theme.PRIMARY}] text-white"
BRAND_SECONDARY = f"bg-[{Theme.BG_TERTIARY_LIGHT}] text-[{Theme.PRIMARY}]"
BRAND_CHIP_BG = f"bg-[{Theme.INPUT_BG}]/40 text-[{Theme.PRIMARY}]"
BLUE_CHIP = f"bg-[{Theme.BG_SECONDARY_LIGHT}] text-[{Theme.SECONDARY}]"
GREEN_CHIP = f"bg-[{Theme.SUCCESS_DARK}] text-white"
SUCCESS_PRIMARY = f"bg-[{Theme.SUCCESS_DARK}] text-white"
ERROR_PRIMARY = f"bg-[{Theme.ERROR_DARK}] text-white"
TEXT_PRIMARY = f"text-[{Theme.TEXT_PRIMARY}]"
TEXT_SECONDARY = f"text-[{Theme.TEXT_DARK}]"
OVERLAY_SCRIM = f"bg-[{Theme.OVERLAY_SCRIM_DARK}]"
BLUR_BAR = f"backdrop-blur-xl bg-[{Theme.BACKGROUND}]/80"
BLUR_BAR_DARK = f"backdrop-blur-xl bg-[{Theme.BACKGROUND}]/85"
DIVIDER = f"border-[{Theme.DIVIDER_LIGHT}]"
MAP_BG = f"bg-[{Theme.TEXT_DARK}]"

# Status chip mapping
STATUS_CHIP_CLASSES = {
    "PENDING_DISPATCH": f"px-3 py-1 text-xs font-medium rounded-full bg-[{Theme.INPUT_BG}]/40 text-[{Theme.PRIMARY}]",
    "ASSIGNED": f"px-3 py-1 text-xs font-medium rounded-full bg-[{Theme.BG_SECONDARY_LIGHT}] text-[{Theme.SECONDARY}]",
    "IN_TRANSIT": f"px-3 py-1 text-xs font-medium rounded-full bg-[{Theme.BG_SECONDARY_LIGHT}] text-[{Theme.SECONDARY}]",
    "DELIVERED": f"px-3 py-1 text-xs font-medium rounded-full bg-[{Theme.SUCCESS_DARK}] text-white",
    "FAILED": f"px-3 py-1 text-xs font-medium rounded-full bg-[#FFDAD6] text-[{Theme.ERROR_DARK}]",
}


class ShipperDeliveryView:
    """Presentation class for Contract Shipper Mobile App using NiceGUI."""

    def __init__(self, controller: ShipperDeliveryController, shipper_id: str = "SHP-001"):
        self.controller = controller
        self.shipper_id = shipper_id
        self._balance_label = None
        self._jobs_container = None
        self._current_view = "dispatch"  # dispatch, in_transit, pickup, ledger
        self._selected_job = None

        # Dialogs for different screens
        self._in_transit_dialog = None
        self._pickup_dialog = None
        self._ledger_dialog = None

    # ─── Public API ───
    def build(self) -> None:
        """Entry point: renders the main dispatch board (mobile portrait)."""
        with ui.column().classes(f"w-full max-w-[414px] mx-auto {BG_PRIMARY} min-h-screen relative"):
            # Main content area
            self._render_dispatch_board()

            # Bottom blur bar (persistent)
            self._render_bottom_blur_bar()

        # Build dialogs once
        self._build_in_transit_dialog()
        self._build_pickup_dialog()
        self._build_ledger_dialog()

    # ─── Dispatch Board (Main Screen) ───
    def _render_dispatch_board(self) -> None:
        with ui.column().classes("w-full px-4 pb-24"):  # pb-24 for bottom bar clearance
            # Top spacing
            ui.element("div").classes("h-4")

            # Top Balance Card (358×92, rx=12, at y=71)
            with ui.card().classes(f"w-[358px] h-[92px] mx-auto {BG_CARD} rounded-xl shadow-lg relative p-4"):
                # Green status indicator (24×24 circle at top-left)
                with ui.element("div").classes("absolute top-3 left-3"):
                    ui.element("div").classes(f"w-6 h-6 rounded-full bg-[{Theme.SUCCESS_DARK}]")

                # Balance content
                with ui.column().classes("w-full h-full items-start justify-center gap-1 ml-2"):
                    ui.label("Unremitted COD Cash").classes(f"text-xs text-[{Theme.TEXT_DARK}]")
                    self._balance_label = ui.label(self._balance_text()).classes(
                        f"text-2xl font-bold text-[{Theme.TEXT_PRIMARY}]"
                    )
                    self._balance_label.props('test-tag=balance-label')
                    ui.label("Cap: 500,000 VND/order").classes(f"text-xs text-[{Theme.TEXT_DARK}]")

            # Search/Filter Bar (326×30, rx=8, at y=117)
            ui.element("div").classes("h-2")
            with ui.row().classes("w-full justify-center"):
                search_input = ui.input(placeholder="Search orders...").classes(
                    f"w-[326px] h-7.5 rounded-lg bg-[{Theme.INPUT_BG}]/60 border-0 text-[{Theme.TEXT_PRIMARY}] placeholder:text-[{Theme.TEXT_DARK}]"
                ).props("dense outlined")
                search_input.props('test-tag=search-orders-input')

            # Job List Container (358×570, rx=12, at y=331)
            ui.element("div").classes("h-3")
            with ui.card().classes(f"w-[358px] h-[570px] mx-auto {BG_CARD} rounded-xl shadow-lg overflow-hidden"):
                # Top accent bar (6px, #A33900)
                ui.element("div").classes(f"w-full h-1.5 bg-[{Theme.PRIMARY}] rounded-t-xl")

                # Job list (scrollable)
                self._jobs_container = ui.column().classes(
                    "w-full h-full overflow-y-auto p-3 gap-3"
                )
                self._render_jobs()

            # Bottom Nav Bar (326×32, rx=8, at y=661)
            ui.element("div").classes("h-3")
            with ui.row().classes("w-full justify-center"):
                with ui.row().classes(f"w-[326px] h-8 rounded-lg {BG_FILTER} items-center gap-4 px-4"):
                    home_btn = ui.button(icon="home", on_click=lambda: None).classes(
                        f"text-[{Theme.TEXT_DARK}]"
                    ).props("flat dense round")
                    home_btn.props('test-tag=nav-home-button')
                    shipping_btn = ui.button(icon="local_shipping", on_click=lambda: None).classes(
                        f"text-[{Theme.PRIMARY}] font-medium"
                    ).props("flat dense round")
                    shipping_btn.props('test-tag=nav-shipping-button')
                    ledger_btn = ui.button(icon="account_balance_wallet", on_click=self._open_ledger).classes(
                        f"text-[{Theme.TEXT_DARK}]"
                    ).props("flat dense round")
                    ledger_btn.props('test-tag=nav-ledger-button')
                    person_btn = ui.button(icon="person", on_click=lambda: None).classes(
                        f"text-[{Theme.TEXT_DARK}]"
                    ).props("flat dense round")
                    person_btn.props('test-tag=nav-person-button')

            # Primary CTA (326×56, rx=8, at y=705)
            ui.element("div").classes("h-2")
            refresh_btn = ui.button(
                "Refresh Dispatches",
                on_click=self._refresh_all,
            ).classes(
                f"w-[326px] h-14 mx-auto rounded-lg bg-[{Theme.PRIMARY}] text-white font-medium text-base"
            ).props("no-caps")
            refresh_btn.props('test-tag=refresh-dispatches-button')

            # Secondary CTA (326×44, rx=12, at y=777)
            ui.element("div").classes("h-2")
            ledger_cta_btn = ui.button(
                "View Shift Ledger",
                on_click=self._open_ledger,
            ).classes(
                f"w-[326px] h-11 mx-auto rounded-xl bg-[{Theme.INPUT_BG}] text-[{Theme.PRIMARY}] font-medium text-sm"
            ).props("no-caps")
            ledger_cta_btn.props('test-tag=view-shift-ledger-button')

    def _render_jobs(self) -> None:
        if self._jobs_container is None:
            return
        self._jobs_container.clear()
        assignments = self.controller.list_assignments()

        with self._jobs_container:
            if not assignments:
                ui.label("No dispatch offers yet. Stage an order in Kitchen KDS first.").classes(
                    f"text-center text-[{Theme.TEXT_DARK}] py-8"
                )
                return

            for job in assignments:
                self._render_job_card(job)

    def _render_job_card(self, job) -> None:
        chip_class = STATUS_CHIP_CLASSES.get(job.status, STATUS_CHIP_CLASSES["PENDING_DISPATCH"])

        with ui.card().classes(f"w-full p-3 {BG_CARD} rounded-lg shadow-sm {DIVIDER}"):
            # Row 1: Assignment ID + Status chip
            with ui.row().classes("w-full items-center justify-between gap-2"):
                ui.label(f"[{job.assignment_id}] Order {job.order_id}").classes(
                    f"font-medium text-[{Theme.TEXT_PRIMARY}] truncate"
                )
                ui.label(job.status.replace("_", " ").title()).classes(chip_class)

            # Row 2: COD amount + QR code
            with ui.row().classes("w-full items-center justify-between gap-2 mt-1"):
                ui.label(f"COD: {job.cod_amount_vnd:,.0f} VND").classes(
                    f"text-sm font-medium text-[{Theme.TEXT_PRIMARY}]"
                )
                ui.label(f"QR: {job.expected_qr_code}").classes(
                    f"text-xs text-[{Theme.TEXT_DARK}] font-mono"
                )

            # Row 3: Actions based on status
            with ui.row().classes("w-full gap-2 mt-2"):
                if job.status == "PENDING_DISPATCH":
                    accept_btn = ui.button(
                        "Accept Dispatch",
                        on_click=lambda aid=job.assignment_id: self._accept(aid),
                    ).classes(
                        f"flex-1 h-10 rounded-lg bg-[{Theme.PRIMARY}] text-white font-medium text-sm"
                    ).props("no-caps")
                    accept_btn.props(f'test-tag=accept-dispatch-{job.assignment_id}')

                elif job.status == "ASSIGNED":
                    qr_in = ui.input("Scanned QR", value=job.expected_qr_code).classes(
                        f"flex-1 h-10 rounded-lg bg-[{Theme.INPUT_BG}] border-0 text-[{Theme.TEXT_PRIMARY}] text-sm"
                    ).props("dense outlined")
                    qr_in.props(f'test-tag=qr-input-{job.assignment_id}')
                    pickup_btn = ui.button(
                        "Pickup",
                        on_click=lambda aid=job.assignment_id, q=qr_in: self._pickup(aid, q.value),
                    ).classes(
                        f"h-10 px-4 rounded-lg bg-[{Theme.PRIMARY}] text-white font-medium text-sm"
                    ).props("no-caps")
                    pickup_btn.props(f'test-tag=pickup-{job.assignment_id}')

                elif job.status == "IN_TRANSIT":
                    in_transit_btn = ui.button(
                        "In Transit",
                        on_click=lambda j=job: self._open_in_transit(j),
                    ).classes(
                        f"flex-1 h-10 rounded-lg bg-[{Theme.SECONDARY}] text-white font-medium text-sm"
                    ).props("no-caps")
                    in_transit_btn.props(f'test-tag=in-transit-{job.assignment_id}')
                    failed_btn = ui.button(
                        "Failed",
                        on_click=lambda aid=job.assignment_id: self._log_failure(aid, "Customer unreachable"),
                    ).classes(
                        f"h-10 px-4 rounded-lg border border-[{Theme.PRIMARY}]/40 bg-[{Theme.INPUT_BG}]/40 text-[{Theme.PRIMARY}] font-medium text-sm"
                    ).props("no-caps")
                    failed_btn.props(f'test-tag=failed-{job.assignment_id}')

    # ─── Bottom Blur Bar (Persistent) ───
    def _render_bottom_blur_bar(self) -> None:
        with ui.element("div").classes(
            f"fixed bottom-0 left-1/2 -translate-x-1/2 w-[390px] h-16 {BLUR_BAR} flex items-center justify-between px-4 z-50"
        ):
            ui.button(icon="arrow_back", on_click=lambda: None).classes(
                f"w-10 h-10 rounded-full bg-white shadow-md text-[{Theme.TEXT_DARK}]"
            ).props("flat dense")
            ui.label("SaigonBite Shipper").classes(f"font-medium text-[{Theme.TEXT_PRIMARY}]")
            ui.avatar("S", color=Theme.PRIMARY, text_color="white", size="32px").classes("rounded-full")

    # ─── In Transit Dialog ───
    def _build_in_transit_dialog(self) -> None:
        self._in_transit_dialog = ui.dialog().classes("w-[406px] max-h-[1053px]")
        with self._in_transit_dialog, ui.card().classes(
            "w-full max-h-[1053px] rounded-2xl p-0 overflow-hidden"
        ).style(f"background: {Theme.BACKGROUND};"):
            # White card (358×298, rx=12)
            with ui.card().classes("w-[358px] mx-auto mt-6 rounded-xl p-4"):
                # Status badge
                ui.label("IN TRANSIT").classes(
                    f"px-3 py-1 text-xs font-medium rounded-full bg-[{Theme.BG_SECONDARY_LIGHT}] text-[{Theme.SECONDARY}] mb-3"
                )

                # Order header
                self._in_transit_order_label = ui.label("Order #ORD-0001").classes(
                    f"text-lg font-semibold text-[{Theme.TEXT_PRIMARY}] mb-1"
                )
                self._in_transit_customer_label = ui.label("Customer Name").classes(
                    f"text-[{Theme.TEXT_DARK}] mb-1"
                )
                self._in_transit_address_label = ui.label("Delivery Address").classes(
                    f"text-sm text-[{Theme.TEXT_DARK}] mb-3"
                )

                # Timer display (large circular)
                with ui.row().classes("w-full justify-center mb-4"):
                    with ui.element("div").classes("relative w-24 h-24"):
                        # SVG circular timer
                        ui.html(f"""
                            <svg width="96" height="96" viewBox="0 0 96 96">
                                <circle cx="48" cy="48" r="42" stroke="{Theme.BG_TERTIARY_LIGHT}" stroke-width="6" fill="none"/>
                                <circle id="timer-circle" cx="48" cy="48" r="42" stroke="{Theme.SECONDARY}" stroke-width="6" fill="none"
                                    stroke-dasharray="264" stroke-dashoffset="0" stroke-linecap="round"
                                    style="transform: rotate(-90deg); transform-origin: center;"/>
                            </svg>
                        """)
                        ui.label("12:34").classes(
                            f"absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 text-xl font-mono font-bold text-[{Theme.TEXT_PRIMARY}]"
                        )

                # Map visualization area (340×340, rx=12, dark #263143 with grid)
                with ui.element("div").classes(
                    f"w-[340px] h-[340px] mx-auto rounded-xl bg-[{Theme.TEXT_DARK}] relative overflow-hidden"
                ):
                    # Grid overlay
                    ui.html("""
                        <svg width="340" height="340" viewBox="0 0 340 340" style="position: absolute; top: 0; left: 0; opacity: 0.1;">
                            <defs>
                                <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
                                    <path d="M 20 0 L 0 0 0 20" fill="none" stroke="white" stroke-width="0.5"/>
                                </pattern>
                            </defs>
                            <rect width="340" height="340" fill="url(#grid)"/>
                        </svg>
                    """)
                    # Map pin / route visualization placeholder
                    ui.label("📍").classes(
                        "absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 text-6xl"
                    )

            # Action buttons
            with ui.column().classes("w-[358px] mx-auto px-4 pb-6 gap-3"):
                # Primary CTA (358×56, rx=12, #A33900)
                self._in_transit_primary_btn = ui.button(
                    "Confirm Drop-off",
                    on_click=lambda: self._dropoff_from_transit(),
                ).classes(
                    f"w-full h-14 rounded-xl bg-[{Theme.PRIMARY}] text-white font-medium text-base"
                ).props("no-caps")
                self._in_transit_primary_btn.props('test-tag=confirm-dropoff-button')

                # Secondary CTA (358×44, rx=12, #E7EEFF)
                self._in_transit_secondary_btn = ui.button(
                    "Log Failed Attempt",
                    on_click=lambda: self._log_failure_from_transit(),
                ).classes(
                    f"w-full h-11 rounded-xl bg-[{Theme.BG_SECONDARY_LIGHT}] text-[{Theme.PRIMARY}] font-medium text-sm"
                ).props("no-caps")
                self._in_transit_secondary_btn.props('test-tag=log-failed-attempt-button')

    def _open_in_transit(self, job) -> None:
        self._selected_job = job
        self._in_transit_order_label.set_text(f"Order {job.order_id}")
        self._in_transit_customer_label.set_text(job.customer_name if hasattr(job, 'customer_name') else "Customer")
        self._in_transit_address_label.set_text(job.delivery_address if hasattr(job, 'delivery_address') else "Address")
        self._in_transit_dialog.open()

    def _dropoff_from_transit(self) -> None:
        if self._selected_job:
            # In real implementation, would show proof/COD inputs
            self._dropoff(self._selected_job.assignment_id, "OTP-4821", self._selected_job.cod_amount_vnd)
            self._in_transit_dialog.close()

    def _log_failure_from_transit(self) -> None:
        if self._selected_job:
            self._log_failure(self._selected_job.assignment_id, "Customer unreachable")
            self._in_transit_dialog.close()

    # ─── Confirm Pickup Dialog ───
    def _build_pickup_dialog(self) -> None:
        self._pickup_dialog = ui.dialog().classes("w-[406px] max-h-[940px]")
        with self._pickup_dialog, ui.card().classes(
            "w-full max-h-[940px] rounded-2xl p-0 overflow-hidden"
        ).style(f"background: {Theme.BACKGROUND};"):
            # Top nav bar
            with ui.row().classes("w-full items-center justify-between px-4 py-3"):
                ui.button(icon="arrow_back", on_click=self._pickup_dialog.close).classes(
                    f"w-8 h-8 rounded-full bg-white shadow-md text-[{Theme.TEXT_DARK}]"
                ).props("flat dense")
                ui.label("Confirm Pickup").classes(f"font-semibold text-[{Theme.TEXT_PRIMARY}]")
                ui.element("div").classes("w-8")  # spacer

            # Order status header card (358×92, rx=12)
            with ui.card().classes("w-[358px] h-[92px] mx-auto mt-4 rounded-xl p-4 shadow-lg"):
                with ui.row().classes("w-full items-center gap-3"):
                    ui.element("div").classes(f"w-6 h-6 rounded-full bg-[{Theme.SUCCESS_DARK}]")
                    with ui.column().classes("gap-0.5"):
                        ui.label("Ready for Pickup").classes(f"font-medium text-[{Theme.TEXT_PRIMARY}]")
                        ui.label("Order #ORD-0001").classes(f"text-sm text-[{Theme.TEXT_DARK}]")
                        ui.label("RACK-A1").classes(f"text-xs font-mono text-[{Theme.SUCCESS_DARK}]")

            # Map area (340×340, rx=12, dark #263143 with grid)
            with ui.element("div").classes(
                f"w-[340px] h-[340px] mx-auto mt-6 rounded-xl bg-[{Theme.TEXT_DARK}] relative overflow-hidden"
            ):
                ui.html("""
                    <svg width="340" height="340" viewBox="0 0 340 340" style="position: absolute; top: 0; left: 0; opacity: 0.1;">
                        <defs>
                            <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
                                <path d="M 20 0 L 0 0 0 20" fill="none" stroke="white" stroke-width="0.5"/>
                            </pattern>
                        </defs>
                        <rect width="340" height="340" fill="url(#grid)"/>
                    </svg>
                """)
                ui.label("🏪 → 📍").classes(
                    "absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 text-4xl"
                )

            # Timer display
            with ui.row().classes("w-full justify-center mt-4"):
                with ui.element("div").classes("relative w-20 h-20"):
                    ui.html(f"""
                        <svg width="80" height="80" viewBox="0 0 80 80">
                            <circle cx="40" cy="40" r="36" stroke="{Theme.BG_TERTIARY_LIGHT}" stroke-width="5" fill="none"/>
                            <circle cx="40" cy="40" r="36" stroke="{Theme.SECONDARY}" stroke-width="5" fill="none"
                                stroke-dasharray="226" stroke-dashoffset="50" stroke-linecap="round"
                                style="transform: rotate(-90deg); transform-origin: center;"/>
                        </svg>
                    """)
                    ui.label("05:00").classes(
                        f"absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 text-lg font-mono font-bold text-[{Theme.TEXT_PRIMARY}]"
                    )

            # Action buttons
            with ui.column().classes("w-[358px] mx-auto px-4 mt-6 pb-6 gap-3"):
                # Primary CTA (358×56, rx=12, #A33900)
                confirm_pickup_btn = ui.button(
                    "Confirm Pickup",
                    on_click=self._confirm_pickup_from_dialog,
                ).classes(
                    f"w-full h-14 rounded-xl bg-[{Theme.PRIMARY}] text-white font-medium text-base"
                ).props("no-caps")
                confirm_pickup_btn.props('test-tag=confirm-pickup-button')

                # Secondary CTA (358×44, rx=12, #E7EEFF)
                cancel_pickup_btn = ui.button(
                    "Cancel",
                    on_click=self._pickup_dialog.close,
                ).classes(
                    f"w-full h-11 rounded-xl bg-[{Theme.BG_SECONDARY_LIGHT}] text-[{Theme.PRIMARY}] font-medium text-sm"
                ).props("no-caps")
                cancel_pickup_btn.props('test-tag=cancel-pickup-button')

            # Bottom blur bar (390×64, #F9F9FF @85% with backdrop blur)
            with ui.element("div").classes(
                f"fixed bottom-0 left-1/2 -translate-x-1/2 w-[390px] h-16 {BLUR_BAR_DARK} flex items-center justify-between px-4"
            ):
                ui.button(icon="arrow_back", on_click=self._pickup_dialog.close).classes(
                    f"w-10 h-10 rounded-full bg-white shadow-md text-[{Theme.TEXT_DARK}]"
                ).props("flat dense")
                ui.label("Confirm Pickup").classes(f"font-medium text-[{Theme.TEXT_PRIMARY}]")
                ui.avatar("S", color=Theme.PRIMARY, text_color="white", size="32px").classes("rounded-full")

    def _confirm_pickup_from_dialog(self) -> None:
        if self._selected_job:
            # Use expected QR for now; in real app would read from input
            self._pickup(self._selected_job.assignment_id, self._selected_job.expected_qr_code)
            self._pickup_dialog.close()

    # ─── Shift Cash Ledger Dialog ───
    def _build_ledger_dialog(self) -> None:
        self._ledger_dialog = ui.dialog().classes("w-[406px] max-h-[958px]")
        with self._ledger_dialog, ui.card().classes(
            "w-full max-h-[958px] rounded-2xl p-0 overflow-hidden"
        ).style(f"background: {Theme.BACKGROUND};"):
            # Top status bar (390×44, #F0F3FF at y=71)
            with ui.element("div").classes(
                f"w-[390px] h-11 mx-auto mt-4 rounded-lg bg-[{Theme.INPUT_BG}] flex items-center justify-between px-4"
            ):
                ui.label("Shift Cash Ledger").classes(f"font-medium text-[{Theme.TEXT_PRIMARY}]")
                ui.element("div").classes(f"w-6 h-6 rounded-full bg-[{Theme.SUCCESS_DARK}]")

            # Summary cards (3 horizontal)
            with ui.row().classes("w-[358px] mx-auto mt-4 gap-2"):
                # Cash card
                with ui.card().classes(f"flex-1 p-3 rounded-xl bg-[{Theme.INPUT_BG}]/30 border-l-4 border-[{Theme.PRIMARY}]"):
                    ui.label("Cash").classes(f"text-xs text-[{Theme.PRIMARY}] font-medium")
                    ui.label("1,250,000 VND").classes(f"text-lg font-bold text-[{Theme.TEXT_PRIMARY}]")

                # Card card
                with ui.card().classes(f"flex-1 p-3 rounded-xl bg-[{Theme.BG_SECONDARY_LIGHT}] border-l-4 border-[{Theme.SECONDARY}]"):
                    ui.label("Card").classes(f"text-xs text-[{Theme.SECONDARY}] font-medium")
                    ui.label("890,000 VND").classes(f"text-lg font-bold text-[{Theme.TEXT_PRIMARY}]")

                # Total card
                with ui.card().classes(f"flex-1 p-3 rounded-xl bg-[{Theme.BORDER}] border-l-4 border-[{Theme.SUCCESS_DARK}]"):
                    ui.label("Total").classes(f"text-xs text-[{Theme.SUCCESS_DARK}] font-medium")
                    ui.label("2,140,000 VND").classes(f"text-lg font-bold text-[{Theme.TEXT_PRIMARY}]")

            # Progress bar (326×12, rx=6, #DEE8FF track, #A33900 fill)
            ui.element("div").classes("h-4")
            with ui.element("div").classes("w-[326px] mx-auto"):
                ui.linear_progress(value=0.65, show_value=False).classes(
                    f"h-3 rounded-full bg-[{Theme.BG_TERTIARY_LIGHT}]"
                ).style(f"background: {Theme.BG_TERTIARY_LIGHT};")
                # Note: NiceGUI linear_progress doesn't easily support custom fill color via classes
                # Would need custom CSS or element

            # Transaction list
            ui.element("div").classes("h-4")
            ui.label("Transactions").classes(f"text-lg font-semibold text-[{Theme.TEXT_PRIMARY}] px-4")
            self._ledger_transactions = ui.column().classes("w-[358px] mx-auto mt-2 gap-2 max-h-[300px] overflow-y-auto")
            self._render_transactions()

            # Circular timer/chart (56px diameter, #5A4138 stroke)
            ui.element("div").classes("h-4")
            with ui.row().classes("w-full justify-center"):
                with ui.element("div").classes("relative w-14 h-14"):
                    ui.html(f"""
                        <svg width="56" height="56" viewBox="0 0 56 56">
                            <circle cx="28" cy="28" r="24" stroke="{Theme.BG_TERTIARY_LIGHT}" stroke-width="4" fill="none"/>
                            <circle cx="28" cy="28" r="24" stroke="#5A4138" stroke-width="4" fill="none"
                                stroke-dasharray="151" stroke-dashoffset="50" stroke-linecap="round"
                                style="transform: rotate(-90deg); transform-origin: center;"/>
                        </svg>
                    """)
                    ui.label("2h").classes(
                        f"absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 text-xs font-bold text-[#5A4138]"
                    )

            # Bottom CTA (326×56, rx=12, #A33900)
            ui.element("div").classes("h-4")
            end_shift_btn = ui.button(
                "End Shift",
                on_click=self._end_shift_check,
            ).classes(
                f"w-[326px] h-14 mx-auto rounded-xl bg-[{Theme.PRIMARY}] text-white font-medium text-base"
            ).props("no-caps")
            end_shift_btn.props('test-tag=end-shift-button')

            # Bottom blur bar (390×64, #F9F9FF @80% with backdrop blur)
            with ui.element("div").classes(
                f"fixed bottom-0 left-1/2 -translate-x-1/2 w-[390px] h-16 {BLUR_BAR} flex items-center justify-between px-4"
            ):
                ui.button(icon="arrow_back", on_click=self._ledger_dialog.close).classes(
                    f"w-10 h-10 rounded-full bg-white shadow-md text-[{Theme.TEXT_DARK}]"
                ).props("flat dense")
                ui.label("Shift Ledger").classes(f"font-medium text-[{Theme.TEXT_PRIMARY}]")
                ui.avatar("S", color=Theme.PRIMARY, text_color="white", size="32px").classes("rounded-full")

    def _render_transactions(self) -> None:
        if self._ledger_transactions is None:
            return
        self._ledger_transactions.clear()

        # Mock transactions - in real app would come from controller
        transactions = [
            {"time": "14:32", "type": "COD", "amount": 150000, "order": "ORD-0042"},
            {"time": "13:15", "type": "COD", "amount": 220000, "order": "ORD-0038"},
            {"time": "12:45", "type": "Card", "amount": 350000, "order": "ORD-0035"},
            {"time": "11:20", "type": "COD", "amount": 180000, "order": "ORD-0031"},
        ]

        with self._ledger_transactions:
            for tx in transactions:
                type_color = f"text-[{Theme.PRIMARY}]" if tx["type"] == "COD" else f"text-[{Theme.SECONDARY}]"
                with ui.card().classes(f"w-full h-9 px-3 {BG_CARD}/80 rounded-lg flex items-center justify-between"):
                    with ui.row().classes("items-center gap-2"):
                        ui.label(tx["time"]).classes(f"text-sm text-[{Theme.TEXT_DARK}] font-mono")
                        ui.label(tx["type"]).classes(f"px-2 py-0.5 text-xs font-medium rounded-full bg-[{Theme.INPUT_BG}] {type_color}")
                        ui.label(f"Order {tx['order']}").classes(f"text-sm text-[{Theme.TEXT_DARK}]")
                    ui.label(f"+{tx['amount']:,.0f} VND").classes(f"text-sm font-medium text-[{Theme.SUCCESS_DARK}]")

    def _open_ledger(self) -> None:
        self._render_transactions()
        self._ledger_dialog.open()

    # ─── Controller Actions (PRESERVED - MUST NOT CHANGE SIGNATURES) ───
    def _balance_text(self) -> str:
        try:
            bal = self.controller.get_cash_balance(self.shipper_id)
            return f"{bal:,.0f} VND"
        except ValueError:
            return "0 VND"

    def _refresh_all(self) -> None:
        if self._balance_label is not None:
            self._balance_label.set_text(self._balance_text())
        self._render_jobs()

    def _accept(self, assignment_id: str) -> None:
        try:
            self.controller.accept_dispatch(assignment_id, self.shipper_id)
            ui.notify(f"Accepted dispatch {assignment_id}", type="positive")
            self._refresh_all()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _pickup(self, assignment_id: str, scanned_qr: str) -> None:
        try:
            dto = self.controller.confirm_pickup(assignment_id, self.shipper_id, scanned_qr)
            ui.notify(f"QR verified — Order {dto.order_id[:8]} IN_TRANSIT", type="positive")
            self._refresh_all()
            # Open in-transit screen
            job = next((j for j in self.controller.list_assignments() if j.assignment_id == assignment_id), None)
            if job:
                self._open_in_transit(job)
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _dropoff(self, assignment_id: str, proof: str, cod_vnd: float) -> None:
        try:
            dto = self.controller.confirm_dropoff(assignment_id, proof, cod_vnd)
            ui.notify(f"Order {dto.order_id[:8]} DELIVERED", type="positive")
            self._refresh_all()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _log_failure(self, assignment_id: str, reason: str) -> None:
        try:
            dto = self.controller.report_failure(assignment_id, reason)
            ui.notify(
                f"Attempt {dto.failed_attempts}/3 logged (Status: {dto.status})",
                type="warning",
            )
            self._refresh_all()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _reconcile(self, deposited_vnd: float) -> None:
        try:
            receipt = self.controller.reconcile_shift_cash(self.shipper_id, deposited_vnd)
            ui.notify(f"Shift reconciled — Receipt {receipt.receipt_code}", type="positive")
            self._refresh_all()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _end_shift_check(self) -> None:
        locked = self.controller.end_shift_check(self.shipper_id)
        if locked:
            ui.notify("Shift locked: remit unremitted COD cash before next shift", type="warning")
        else:
            ui.notify("Shift clear: 0 VND unremitted cash", type="positive")
