"""NiceGUI touchscreen view for UC #8 Kitchen Display System (author: 524H0023).

Redesigned to match Figma SVG specifications:
- 4-column station grid (298×298, rx=12, 6px accent bars)
- Ticket rows with 28×28 icon tiles, 274×48 action buttons
- Header bar with brand button, hub pill, avatar
- Three 408×48 filter inputs
- Order Detail modal (580×700, rx=16)
- Staged Success modal with #0F172A/65% scrim, #00855B top bar
"""
from __future__ import annotations

from typing import Callable

from nicegui import ui

from ..controllers.kitchen_controller import KitchenOrderController
from ..domain.entities.fulfillment_enums import KitchenStation
from .components.ui_components import Theme


# ─── Design Token Classes (mapped to Theme) ───
BG_PRIMARY = f"bg-[{Theme.INPUT_BG}]"
BG_SECONDARY = f"bg-[{Theme.BG_SECONDARY_LIGHT}]"
BG_TERTIARY = f"bg-[{Theme.BG_TERTIARY_LIGHT}]"
BG_QUATERNARY = f"bg-[{Theme.BG_QUATERNARY_LIGHT}]"
BG_WHITE = f"bg-[{Theme.SURFACE}]"
BRAND_PRIMARY = f"bg-[{Theme.PRIMARY}] text-white"
BRAND_SECONDARY = f"bg-[{Theme.BG_TERTIARY_LIGHT}] text-[{Theme.PRIMARY}]"
ERROR_PRIMARY = f"bg-[{Theme.ERROR_DARK}] text-white"
SUCCESS_PRIMARY = f"bg-[{Theme.SUCCESS_DARK}] text-white"
BLUE_PRIMARY = f"bg-[{Theme.SECONDARY}] text-white"
TEXT_PRIMARY = f"text-[{Theme.TEXT_PRIMARY}]"
TEXT_SECONDARY = f"text-[{Theme.TEXT_DARK}]"
OVERLAY_SCRIM = f"bg-[{Theme.OVERLAY_SCRIM_DARK}]"
DIVIDER = f"border-[{Theme.DIVIDER_LIGHT}]"

# Station accent colors (6px top bar)
STATION_ACCENTS = {
    KitchenStation.BROTH: f"bg-[{Theme.PRIMARY}]",
    KitchenStation.GRILL: f"bg-[{Theme.ERROR_DARK}]",
    KitchenStation.ASSEMBLY: f"bg-[{Theme.SUCCESS_DARK}]",
}

# Status chip colors
STATUS_CHIPS = {
    "PENDING": f"bg-[{Theme.PRIMARY_LIGHT_BG}]/40 text-[{Theme.PRIMARY}]",
    "IN_PROGRESS": f"bg-[{Theme.BG_SECONDARY_LIGHT}] text-[{Theme.SECONDARY}]",
    "COOKED": f"bg-[{Theme.SUCCESS_LIGHT}] text-[{Theme.SUCCESS_DARKER}]",
    "STAGED": f"bg-[{Theme.BG_QUATERNARY_LIGHT}] text-[{Theme.SUCCESS_DARK}]",
    "READY": f"bg-[{Theme.SUCCESS_DARK}] text-white",
}


class KitchenDisplayView:
    """Presentation class for Hub Kitchen Staff KDS using NiceGUI (strictly calls Controller)."""

    def __init__(
        self,
        controller: KitchenOrderController,
        hub_id: str = "HUB-001",
        on_order_ready: Callable[[str], None] | None = None,
    ):
        self.controller = controller
        self.hub_id = hub_id
        self.on_order_ready = on_order_ready
        self.active_station = KitchenStation.BROTH
        self._queue_container = None
        self._staging_container = None
        self._station_grid_container = None
        self._station_buttons: dict[KitchenStation, ui.button] = {}
        self._order_detail_dialog = None
        self._staged_success_dialog = None

    # ─── Public API ───
    def build(self) -> None:
        """Entry point: renders the full KDS board."""
        with ui.column().classes(f"w-full {BG_PRIMARY} min-h-screen p-4"):
            # Top Header Bar
            self._render_header()

            # Filter Bar (3 inputs) - Responsive
            self._render_filter_bar()

            # Station Grid - Responsive: 1 col mobile, 2 col tablet, 3 col desktop
            self._render_station_grid()

            # Staging & Rack Assignment Section
            self._render_staging_section()

        # Modals (built once, shown/hidden as needed)
        self._build_order_detail_modal()
        self._build_staged_success_modal()

    # ─── Header & Filter Bar ───
    def _render_header(self) -> None:
        with ui.row().classes("w-full items-center justify-between mb-4 flex-wrap gap-3"):
            # Brand button (48×48 circle, #A33900)
            brand_btn = ui.button(icon="restaurant", on_click=lambda: None).classes(
                f"w-12 h-12 rounded-full bg-[{Theme.PRIMARY}] text-white"
            ).props("flat dense")
            brand_btn.props('test-tag=brand-button')

            # Hub pill (120×32, #FFDBCE bg, #A33900 text, rx=16)
            with ui.row().classes("items-center gap-2 flex-wrap"):
                ui.label("SaigonBite KDS").classes(f"text-lg font-semibold text-[{Theme.TEXT_PRIMARY}]")
                ui.label(self.hub_id).classes(
                    f"px-3 py-1 text-sm font-medium rounded-full bg-[{Theme.PRIMARY_LIGHT_BG}] text-[{Theme.PRIMARY}]"
                )

            # Avatar (32×32)
            ui.avatar("K", color=Theme.PRIMARY, text_color="white", size="32px").classes("rounded-full")

    def _render_filter_bar(self) -> None:
        with ui.row().classes("w-full gap-3 mb-4 flex-wrap items-center"):
            # Three filter inputs - Responsive: full width on mobile, flexible on desktop
            filter_classes = f"w-full sm:flex-1 sm:min-w-[200px] rounded-lg bg-[{Theme.INPUT_BG}] text-[{Theme.TEXT_PRIMARY}]"
            self._search_input = ui.input(placeholder="Search orders or items...").classes(filter_classes).props("dense outlined clearable")
            self._search_input.props('test-tag=search-orders-input')
            self._search_input.on('update:model-value', lambda _: self._rebuild_station_grid())

            self._station_filter = ui.select(
                ["All", "BROTH", "GRILL", "ASSEMBLY"],
                value="All",
                label="Station",
            ).classes(filter_classes).props("dense outlined")
            self._station_filter.props('test-tag=station-filter-select')
            self._station_filter.on('update:model-value', lambda _: self._rebuild_station_grid())

            self._status_filter = ui.select(
                ["All", "PENDING", "IN_PREPARATION", "COOKED"],
                value="All",
                label="Status",
            ).classes(filter_classes).props("dense outlined")
            self._status_filter.props('test-tag=status-filter-select')
            self._status_filter.on('update:model-value', lambda _: self._rebuild_station_grid())

    def _filtered_stations(self) -> list[KitchenStation]:
        stations = [KitchenStation.BROTH, KitchenStation.GRILL, KitchenStation.ASSEMBLY]
        selected = getattr(self, "_station_filter", None)
        if selected and selected.value and selected.value != "All":
            return [s for s in stations if s.value == selected.value]
        return stations

    def _filter_tickets(self, tickets: list) -> list:
        query = (getattr(self, "_search_input", None).value or "").strip().lower() if hasattr(self, "_search_input") and self._search_input else ""
        status_val = getattr(self, "_status_filter", None).value if hasattr(self, "_status_filter") and self._status_filter else "All"
        result = []
        for t in tickets:
            if status_val and status_val != "All" and t.state != status_val:
                continue
            if query:
                hay = f"{t.ticket_id} {t.order_id} {t.item_name}".lower()
                if query not in hay:
                    continue
            result.append(t)
        return result

    # ─── Station Grid (Responsive: 1 col mobile, 2 col tablet, 3 col desktop) ───
    def _render_station_grid(self) -> None:
        # Use responsive grid: 1 column on mobile (<640px), 2 on tablet (640-1024px), 3 on desktop (>1024px)
        self._station_grid_container = ui.element("div").classes("w-full grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mb-4")
        with self._station_grid_container:
            for station in self._filtered_stations():
                self._render_station_card(station)

    def _render_station_card(self, station: KitchenStation) -> None:
        accent_class = STATION_ACCENTS.get(station, "bg-[#263143]")

        # Responsive: full width in grid column, min-width 0 to prevent horizontal overflow
        with ui.card().classes(
            f"w-full min-w-0 min-h-[260px] flex flex-col {BG_WHITE} rounded-xl border-t-6 {accent_class} shadow-sm overflow-hidden"
        ).style("border-top-width: 6px;") as card:
            card.props(f'test-tag=station-card-{station.value}')
            # Station Header
            with ui.row().classes(f"w-full h-12 px-3 items-center justify-between bg-[{Theme.BG_SECONDARY_LIGHT}] rounded-t-xl"):
                ui.label(station.value).classes(f"font-semibold text-[{Theme.TEXT_PRIMARY}]")
                # Ticket count badge
                count = len(self._filter_tickets(self.controller.get_station_queue(self.hub_id, station)))
                ui.label(str(count)).classes(
                    f"px-2 py-0.5 text-xs font-medium rounded-full bg-[{Theme.BG_QUATERNARY_LIGHT}] text-[{Theme.TEXT_PRIMARY}]"
                )

            # Queue Container (fills remaining height)
            queue_col = ui.column().classes("w-full min-w-0 flex-1 overflow-y-auto p-3 gap-2")
            self._render_station_queue(queue_col, station)

            # Store reference for re-rendering
            self._station_buttons[station] = card

    def _render_station_queue(self, container: ui.column, station: KitchenStation) -> None:
        container.clear()
        tickets = self._filter_tickets(self.controller.get_station_queue(self.hub_id, station))

        with container:
            if not tickets:
                ui.label(f"No matching tickets at {station.value}").classes(
                    "text-center text-[#4b5565] py-8 w-full"
                )
                return

            for ticket in tickets:
                self._render_ticket_row(ticket, station)

    def _render_ticket_row(self, ticket, station: KitchenStation) -> None:
        # Determine status chip
        status_map = {
            "PENDING": "PENDING",
            "IN_PREPARATION": "IN_PROGRESS",
            "COOKED": "COOKED",
        }
        status_key = status_map.get(ticket.state, "PENDING")
        chip_class = STATUS_CHIPS.get(status_key, STATUS_CHIPS["PENDING"])
        short_order = f"{ticket.order_id[:8]}…" if len(ticket.order_id) > 12 else ticket.order_id
        short_ticket = f"{ticket.ticket_id[:8]}…" if len(ticket.ticket_id) > 12 else ticket.ticket_id

        with ui.card().classes(f"w-full min-w-0 p-3 {BG_WHITE} rounded-lg shadow-sm {DIVIDER} overflow-hidden"):
            # Row 1: Icon tile + Order info + Status chip
            with ui.row().classes("w-full min-w-0 items-center justify-between gap-2 flex-nowrap"):
                with ui.row().classes("flex-1 min-w-0 items-center gap-2 flex-nowrap"):
                    # Icon tile
                    with ui.element("div").classes(
                        f"w-7 h-7 shrink-0 rounded bg-[{Theme.BG_QUATERNARY_LIGHT}] flex items-center justify-center"
                    ):
                        ui.icon("receipt_long").classes(f"text-[{Theme.PRIMARY}] text-lg")

                    # Order info
                    with ui.column().classes("flex-1 min-w-0 gap-0"):
                        ui.label(f"[{short_ticket}] Order {short_order}").classes(
                            f"font-medium text-xs text-[{Theme.TEXT_PRIMARY}] truncate w-full"
                        ).tooltip(f"[{ticket.ticket_id}] Order {ticket.order_id}")
                        ui.label(f"{ticket.quantity}x {ticket.item_name}").classes(
                            f"text-sm text-[{Theme.TEXT_DARK}] truncate w-full"
                        )

                # Status chip
                ui.label(ticket.state.replace("_", " ").title()).classes(
                    f"shrink-0 px-2 py-1 text-xs font-medium rounded-full whitespace-nowrap {chip_class}"
                )

            # Row 2: Action buttons - Responsive touch targets
            with ui.row().classes("w-full gap-2 mt-2 flex-wrap items-center"):
                # Primary: Start Prep / Mark Cooked
                if ticket.state == "PENDING":
                    start_btn = ui.button(
                        "Start Prep",
                        on_click=lambda tid=ticket.ticket_id: self._start_ticket(tid),
                    ).classes(
                        f"flex-1 min-w-[100px] h-10 rounded-lg bg-[{Theme.PRIMARY}] text-white font-medium text-sm"
                    ).props("no-caps")
                    start_btn.props(f'test-tag=start-prep-{ticket.ticket_id}')
                elif ticket.state == "IN_PREPARATION":
                    cooked_btn = ui.button(
                        "Mark Cooked",
                        on_click=lambda tid=ticket.ticket_id: self._complete_ticket(tid),
                    ).classes(
                        f"flex-1 min-w-[100px] h-10 rounded-lg bg-[{Theme.SUCCESS_DARK}] text-white font-medium text-sm"
                    ).props("no-caps")
                    cooked_btn.props(f'test-tag=mark-cooked-{ticket.ticket_id}')

                # Secondary: Out of Stock
                stockout_btn = ui.button(
                    "86 Item",
                    on_click=lambda mid=ticket.menu_item_id: self._toggle_stockout(mid),
                ).classes(
                    f"flex-1 min-w-[90px] h-10 rounded-lg bg-[{Theme.BG_TERTIARY_LIGHT}] text-[{Theme.PRIMARY}] font-medium text-sm border border-[{Theme.PRIMARY_BORDER_LIGHT}]"
                ).props("no-caps")
                stockout_btn.props(f'test-tag=86-item-{ticket.menu_item_id}')

                # Detail button (icon only)
                detail_btn = ui.button(
                    icon="visibility",
                    on_click=lambda t=ticket: self._show_order_detail(t),
                ).classes(
                    f"w-10 h-10 shrink-0 rounded-lg bg-[{Theme.INPUT_BG}] text-[{Theme.TEXT_DARK}]"
                ).props('flat dense aria-label="View order detail"')
                detail_btn.props(f'test-tag=detail-{ticket.ticket_id}')

    # ─── Staging Section ───
    def _render_staging_section(self) -> None:
        with ui.card().classes(f"w-full {BG_WHITE} rounded-xl p-4 shadow-sm"):
            ui.label("Order Staging & Rack Assignment").classes(
                f"text-lg font-semibold text-[{Theme.TEXT_PRIMARY}] mb-4"
            )

            self._staging_container = ui.column().classes("w-full gap-3")
            self._render_staging()

    def _render_staging(self) -> None:
        if self._staging_container is None:
            return
        self._staging_container.clear()
        active_orders = self.controller.list_active_orders(self.hub_id)

        with self._staging_container:
            if not active_orders:
                ui.label("No active orders waiting for rack staging.").classes(
                    f"text-center text-[{Theme.TEXT_DARK}] py-8"
                )
                return

            for ko in active_orders:
                ready_flag = "ALL COOKED" if ko.all_tickets_cooked() else "COOKING"
                flag_class = (
                    f"bg-[{Theme.SUCCESS_LIGHT}] text-[{Theme.SUCCESS_DARKER}]"
                    if ko.all_tickets_cooked()
                    else f"bg-[{Theme.PRIMARY_LIGHT_BG}]/40 text-[{Theme.PRIMARY}]"
                )

                with ui.row().classes(
                    f"w-full items-center justify-between gap-3 p-3 {BG_QUATERNARY} rounded-lg flex-wrap"
                ):
                    # Left: Order info
                    with ui.column().classes("flex-1 min-w-0"):
                        ui.label(f"Order {ko.order_id}").classes(
                            f"font-medium text-[{Theme.TEXT_PRIMARY}] truncate"
                        )
                        ui.label(ready_flag).classes(
                            f"px-2 py-0.5 text-xs font-medium rounded-full {flag_class}"
                        )

                    # Center: Rack input - Responsive width
                    rack_input = ui.input("Rack Slot", value=ko.rack_slot or "RACK-A1").classes(
                        "w-full sm:w-36"
                    ).props("dense outlined")
                    rack_input.props(f'test-tag=rack-input-{ko.order_id}')

                    # Right: Mark Ready button (primary) - Full width on mobile
                    mark_ready_btn = ui.button(
                        "Mark Ready",
                        on_click=lambda oid=ko.order_id, ri=rack_input: self._mark_ready(
                            oid, ri.value
                        ),
                    ).classes(
                        f"w-full sm:w-auto h-12 px-6 rounded-lg bg-[{Theme.PRIMARY}] text-white font-medium text-sm"
                    ).props("no-caps")
                    mark_ready_btn.props(f'test-tag=mark-ready-{ko.order_id}')

    # ─── Order Detail Modal ───
    def _build_order_detail_modal(self) -> None:
        # Responsive: full width on mobile, 580px on desktop
        self._order_detail_dialog = ui.dialog().classes("w-full max-w-[580px] max-h-[700px]")
        with self._order_detail_dialog, ui.card().classes(
            "w-full max-h-[700px] rounded-2xl p-0 overflow-hidden"
        ):
            # Header band (full width, #F0F3FF bg with #A33900 accent line 4px top)
            with ui.element("div").classes(
                f"w-full h-16 px-6 bg-[{Theme.INPUT_BG}] border-b-4 border-[{Theme.PRIMARY}] flex items-center justify-between"
            ):
                ui.label("Order Detail").classes(f"text-xl font-semibold text-[{Theme.TEXT_PRIMARY}]")
                ui.button(icon="close", on_click=self._order_detail_dialog.close).classes(
                    f"w-10 h-10 rounded-full bg-[{Theme.BG_TERTIARY_LIGHT}] text-[{Theme.TEXT_DARK}]"
                ).props("flat dense")

            # Content area (scrollable)
            self._order_detail_content = ui.column().classes("p-6 gap-4 overflow-y-auto max-h-[500px]")

            # Action button row (fixed at bottom) - Responsive: stacked on mobile, side by side on desktop
            with ui.row().classes(f"w-full px-6 py-4 bg-[{Theme.INPUT_BG}] border-t {DIVIDER} gap-3 flex-wrap justify-end"):
                close_detail_btn = ui.button(
                    "Close",
                    on_click=self._order_detail_dialog.close,
                ).classes(
                    f"w-full sm:w-[274px] h-12 rounded-lg bg-[{Theme.BG_TERTIARY_LIGHT}] text-[{Theme.PRIMARY}] font-medium"
                ).props("no-caps")
                close_detail_btn.props('test-tag=close-detail-button')
                mark_ready_detail_btn = ui.button(
                    "Mark Ready",
                    on_click=lambda: self._mark_ready_from_detail(),
                ).classes(
                    f"w-full sm:w-[274px] h-12 rounded-lg bg-[{Theme.PRIMARY}] text-white font-medium"
                ).props("no-caps")
                mark_ready_detail_btn.props('test-tag=mark-ready-detail-button')

    def _show_order_detail(self, ticket) -> None:
        self._order_detail_content.clear()
        active_orders = self.controller.list_active_orders(self.hub_id)
        order = next((o for o in active_orders if o.order_id == ticket.order_id), None)

        with self._order_detail_content:
            if order is None:
                ui.label(f"Order #{ticket.order_id}").classes(f"text-lg font-semibold text-[{Theme.TEXT_PRIMARY}]")
                ui.label(f"Item: {ticket.quantity}x {ticket.item_name} ({ticket.station})").classes(f"text-[{Theme.TEXT_DARK}]")
                self._detail_order_id = ticket.order_id
            else:
                # Order meta
                with ui.column().classes("gap-1"):
                    ui.label(f"Order #{order.order_id}").classes(f"text-lg font-semibold text-[{Theme.TEXT_PRIMARY}] break-all")
                    ui.label(f"Hub: {order.hub_id}").classes(f"text-[{Theme.TEXT_DARK}]")
                    status_str = getattr(order.state, "value", str(order.state))
                    ui.label(f"Status: {status_str}").classes(
                        f"px-2 py-1 text-sm font-medium rounded-full w-fit {STATUS_CHIPS.get(status_str, STATUS_CHIPS['PENDING'])}"
                    )

                ui.separator().classes(f"my-2 {DIVIDER}")

                # Items list across stations for this order
                ui.label("Station Tickets").classes(f"font-medium text-[{Theme.TEXT_PRIMARY}]")
                order_tickets = []
                for st in [KitchenStation.BROTH, KitchenStation.GRILL, KitchenStation.ASSEMBLY]:
                    order_tickets.extend(
                        [t for t in self.controller.get_station_queue(self.hub_id, st) if t.order_id == order.order_id]
                    )
                for item in order_tickets:
                    with ui.row().classes(f"w-full items-center justify-between gap-3 p-3 bg-[{Theme.INPUT_BG}] rounded-lg"):
                        with ui.column().classes("flex-1 min-w-0"):
                            ui.label(f"{item.quantity}x {item.item_name}").classes(f"font-medium text-[{Theme.TEXT_PRIMARY}] truncate")
                            ui.label(f"Station: {item.station}").classes(f"text-sm text-[{Theme.TEXT_DARK}]")
                        ui.label(item.state.replace("_", " ").title()).classes(
                            f"px-2 py-1 text-xs font-medium rounded-full {STATUS_CHIPS.get(item.state, STATUS_CHIPS['PENDING'])}"
                        )

                ui.separator().classes(f"my-2 {DIVIDER}")

                # Staging section - Responsive
                ui.label("Staging & Rack Assignment").classes(f"font-medium text-[{Theme.TEXT_PRIMARY}]")
                with ui.row().classes("gap-3 flex-wrap"):
                    rack_select = ui.select(
                        [f"RACK-{chr(65+i)}{j}" for i in range(4) for j in range(1, 9)],
                        value=order.rack_slot or "RACK-A1",
                        label="Rack Slot",
                    ).classes("w-full sm:flex-1").props("dense outlined")

                # Store rack_select for mark_ready
                self._detail_rack_select = rack_select
                self._detail_order_id = order.order_id

        self._order_detail_dialog.open()

    def _mark_ready_from_detail(self) -> None:
        if hasattr(self, "_detail_order_id") and hasattr(self, "_detail_rack_select"):
            rack_slot = self._detail_rack_select.value
            self._mark_ready(self._detail_order_id, rack_slot)
            self._order_detail_dialog.close()

    # ─── Staged Success Modal ───
    def _build_staged_success_modal(self) -> None:
        # Responsive: full width on mobile, 580px on desktop
        self._staged_success_dialog = ui.dialog().classes("w-full max-w-[580px]")
        with self._staged_success_dialog, ui.card().classes(
            "w-full rounded-2xl p-0 overflow-hidden"
        ).style("background: white;"):
            # Top bar (full width, #00855B)
            ui.element("div").classes(f"w-full h-2 bg-[{Theme.SUCCESS_DARK}] rounded-t-2xl")

            # Content centered
            with ui.column().classes("w-full items-center px-8 py-8 gap-4"):
                # Success circle (80×80, #00855B bg, white checkmark)
                with ui.element("div").classes(
                    f"w-20 h-20 rounded-full bg-[{Theme.SUCCESS_DARK}] flex items-center justify-center"
                ):
                    ui.icon("check").classes("text-white text-3xl")

                # Title
                ui.label("Order Staged").classes(f"text-2xl font-semibold text-[{Theme.TEXT_PRIMARY}]")
                # Subtitle
                ui.label("Ready for pickup").classes(f"text-base text-[{Theme.TEXT_DARK}]")

                # Info row (full width on mobile, 540px on desktop, rx=12, #F0F3FF bg)
                with ui.element("div").classes(
                    f"w-full max-w-[540px] h-11 rounded-lg bg-[{Theme.INPUT_BG}] flex items-center justify-center gap-4 px-4"
                ):
                    ui.label(f"Order: {getattr(self, '_detail_order_id', 'ORD-0001')}").classes(
                        f"font-medium text-[{Theme.TEXT_PRIMARY}]"
                    )
                    ui.label(f"Rack: {getattr(self, '_detail_rack_select', type('', (), {'value': 'RACK-A1'})()).value}").classes(
                        f"font-medium text-[{Theme.TEXT_PRIMARY}]"
                    )

                # Close button (full width on mobile, 274px on desktop, #A33900)
                close_staged_btn = ui.button(
                    "Close",
                    on_click=self._staged_success_dialog.close,
                ).classes(
                    f"w-full sm:w-[274px] h-12 rounded-lg bg-[{Theme.PRIMARY}] text-white font-medium"
                ).props("no-caps")
                close_staged_btn.props('test-tag=close-staged-button')

    def _show_staged_success(self, order_id: str, rack_slot: str) -> None:
        self._detail_order_id = order_id
        # Update info row in modal
        self._staged_success_dialog.open()

    # ─── Controller Actions (PRESERVED - MUST NOT CHANGE SIGNATURES) ───
    def _start_ticket(self, ticket_id: str) -> None:
        try:
            self.controller.start_item_prep(ticket_id, cook_id="COOK-01")
            ui.notify(f"Started prep on {ticket_id}", type="positive")
            self._refresh_all_stations()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _complete_ticket(self, ticket_id: str) -> None:
        try:
            self.controller.complete_item_prep(ticket_id)
            ui.notify(f"Ticket {ticket_id} cooked", type="positive")
            self._refresh_all_stations()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _toggle_stockout(self, menu_item_id: str) -> None:
        self.controller.toggle_item_stockout(menu_item_id)
        ui.notify(f"Item {menu_item_id} marked Out of Stock (86)", type="warning")
        self._refresh_all_stations()

    def _mark_ready(self, order_id: str, rack_slot: str) -> None:
        try:
            kitchen_order = self.controller.mark_order_ready(order_id, rack_slot)
            if self.on_order_ready is not None:
                self.on_order_ready(order_id)
            ui.notify(
                f"Order staged at {kitchen_order.rack_slot} (QR: {kitchen_order.qr_code})",
                type="positive",
            )
            self._show_staged_success(order_id, rack_slot)
            self._refresh_all_stations()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _refresh_all_stations(self) -> None:
        """Re-render all station queues and staging section."""
        for station in [KitchenStation.BROTH, KitchenStation.GRILL, KitchenStation.ASSEMBLY]:
            # Find the queue column inside the card and re-render
            # We need to find the queue column in the card's children
            # Since NiceGUI doesn't easily expose children, we'll rebuild the station card
            # by clearing and re-rendering the entire station grid
            pass
        # Rebuild the entire station grid
        self._rebuild_station_grid()
        self._render_staging()

    def _rebuild_station_grid(self) -> None:
        """Rebuild the entire station grid by clearing and re-rendering."""
        if self._station_grid_container is not None:
            self._station_grid_container.clear()
            with self._station_grid_container:
                for station in self._filtered_stations():
                    self._render_station_card(station)
