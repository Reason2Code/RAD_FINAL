"""NiceGUI Brand Detail & Menu Item Management view for UC #14 (author: 524H0006)."""
from __future__ import annotations

from collections.abc import Callable

from nicegui import ui

from ..controllers.menu_catalog_controller import MenuCatalogController
from ..controllers.menu_item_dto import MenuItemDTO
from ..domain.entities.catalog_enums import MenuItemState, StationType
from .components import Theme


class BrandDetailView:
    """Dedicated presentation view for managing one VirtualBrand and its MenuItems (UC #14)."""

    def __init__(
        self,
        controller: MenuCatalogController,
        brand_id: str,
        on_back: Callable[[], None] | None = None,
    ):
        self.controller = controller
        self.brand_id = brand_id
        self.on_back = on_back
        self._search_query: str = ""
        self._station_filter: str = "ALL"
        self._item_state_filter: str = "ALL"

        self._root_container = None
        self._items_container = None

    def build(self) -> None:
        self._root_container = ui.column().classes("w-full max-w-7xl mx-auto gap-5 py-2")
        self._render_page()

    def _go_back(self) -> None:
        if self.on_back is not None:
            self.on_back()
        else:
            ui.navigate.to("/catalog")

    def _hub_lookup(self) -> dict[str, object]:
        return {hub.hub_id: hub for hub in self.controller.list_hubs()}

    def _brand_code(self, brand_name: str, brand_id: str) -> str:
        words = [w[0].upper() for w in brand_name.split() if w and w[0].isalnum()]
        if len(words) >= 3:
            return "".join(words[:3])
        cleaned = "".join(ch.upper() for ch in brand_name if ch.isalnum())
        return (cleaned[:3] or brand_id[:3]).upper()

    def _render_page(self) -> None:
        if self._root_container is None:
            return
        self._root_container.clear()

        with self._root_container:
            with ui.row().classes("w-full items-center justify-between"):
                back_btn = ui.button(
                    "Back to Virtual Brands",
                    icon="arrow_back",
                    on_click=self._go_back,
                ).props("flat no-caps color=grey-8").classes("font-semibold")
                back_btn.props('test-tag=back-to-brands-button')

            try:
                brand = self.controller.get_brand(self.brand_id)
            except ValueError:
                with ui.card().classes("w-full p-8 items-center text-center gap-3"):
                    ui.icon("error_outline").classes("text-4xl text-red-500")
                    ui.label(f"Virtual brand '{self.brand_id}' was not found.").classes(
                        "text-lg font-bold text-[#111C2D]"
                    )
                    ui.button(
                        "Return to Brand Directory",
                        on_click=self._go_back,
                    ).props("unelevated no-caps color=deep-orange-9")
                return

            hub_map = self._hub_lookup()
            hub = hub_map.get(brand.assigned_hub_id)
            hub_label = (
                f"{brand.assigned_hub_id} — {hub.name} ({hub.district})"
                if hub is not None
                else brand.assigned_hub_id
            )
            code = self._brand_code(brand.brand_name, brand.brand_id)

            # Brand Detail Header Card
            with ui.column().classes(
                "w-full bg-white rounded-xl border border-[#D8E3FB] shadow-sm overflow-hidden"
            ):
                ui.element("div").classes("w-full h-1.5 bg-[#CC4900]")
                with ui.row().classes(
                    "w-full px-6 py-5 items-start justify-between gap-4 flex-wrap"
                ):
                    with ui.row().classes("items-start gap-4"):
                        ui.label(code).classes(
                            f"px-3 py-2 rounded-lg bg-[{Theme.INPUT_BG}] border border-[{Theme.BORDER}] "
                            f"text-[{Theme.TEXT_PRIMARY}] font-mono text-base font-extrabold tracking-wider"
                        )
                        with ui.column().classes("gap-1"):
                            with ui.row().classes("items-center gap-2 flex-wrap"):
                                ui.label(brand.brand_name).classes(
                                    f"text-2xl font-extrabold text-[{Theme.TEXT_PRIMARY}] tracking-tight"
                                )
                                if not brand.is_archived:
                                    ui.label("ACTIVE").classes(
                                        "px-2.5 py-0.5 rounded-full bg-emerald-50 border "
                                        "border-emerald-200 text-emerald-700 text-xs font-bold"
                                    )
                                else:
                                    ui.label("INACTIVE").classes(
                                        f"px-2.5 py-0.5 rounded-full bg-[{Theme.INPUT_BG}] border "
                                        f"border-[{Theme.BORDER}] text-[{Theme.TEXT_PRIMARY}]/70 text-xs font-bold"
                                    )
                            ui.label(
                                f"{brand.cuisine_type} • ID: {brand.brand_id}"
                            ).classes(f"text-xs font-mono text-[{Theme.TEXT_PRIMARY}]/70")
                            if brand.brand_description:
                                ui.label(brand.brand_description).classes(
                                    f"text-sm text-[{Theme.TEXT_PRIMARY}]/70 mt-0.5"
                                )
                            with ui.row().classes("items-center gap-1.5 mt-1"), \
                                 ui.row().classes(
                                    f"items-center gap-1 px-2.5 py-0.5 rounded-full bg-[{Theme.BG_SECONDARY_LIGHT}]/40 "
                                    f"border border-[{Theme.SECONDARY}]/20 text-[{Theme.SECONDARY}] text-xs font-semibold"
                                ):
                                    ui.icon("location_on").classes("text-xs")
                                    ui.label(hub_label)

                    with ui.row().classes("items-center gap-2 flex-wrap"):
                        edit_brand_btn = ui.button(
                            "Edit Brand",
                            icon="edit",
                            on_click=lambda b=brand: self._open_edit_brand_dialog(b),
                        ).props("outline no-caps color=grey-8").classes(
                            "rounded-lg font-semibold border-[#D8E3FB]"
                        )
                        edit_brand_btn.props('test-tag=edit-brand-button')
                        reassign_hub_btn = ui.button(
                            "Reassign Hub",
                            icon="hub",
                            on_click=lambda b=brand: self._open_reassign_hub_dialog(b),
                        ).props("outline no-caps color=light-blue-9").classes(
                            "rounded-lg font-semibold border-[#006398]"
                        )
                        reassign_hub_btn.props('test-tag=reassign-hub-button')
                        if not brand.is_archived:
                            archive_brand_btn = ui.button(
                                "Archive Brand",
                                icon="archive",
                                on_click=self._deactivate_brand,
                            ).props("outline no-caps color=negative").classes(
                                "rounded-lg font-semibold"
                            )
                            archive_brand_btn.props('test-tag=archive-brand-button')
                        else:
                            restore_brand_btn = ui.button(
                                "Restore Brand",
                                icon="unarchive",
                                on_click=self._activate_brand,
                            ).props("unelevated no-caps color=positive").classes(
                                "rounded-lg font-semibold"
                            )
                            restore_brand_btn.props('test-tag=restore-brand-button')

            # Brand Menu KPI Summary Row
            all_brand_items = self.controller.list_menu_items(
                brand_id=brand.brand_id, include_archived=True
            )
            available_count = sum(
                1 for i in all_brand_items if i.item_state == MenuItemState.AVAILABLE
            )
            stockout_count = sum(
                1 for i in all_brand_items if i.item_state == MenuItemState.OUT_OF_STOCK
            )
            archived_count = sum(1 for i in all_brand_items if i.is_archived)
            active_total = available_count + stockout_count

            with ui.element("div").classes(
                "w-full grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 items-stretch"
            ):
                self._stat_card("ACTIVE SKUs", str(active_total), f"bg-[{Theme.PRIMARY_LIGHT}]", f"text-[{Theme.TEXT_PRIMARY}]")
                self._stat_card(
                    "AVAILABLE (IN STOCK)",
                    str(available_count),
                    f"bg-[{Theme.SUCCESS_DARK}]",
                    f"text-[{Theme.SUCCESS_DARK}]",
                )
                self._stat_card(
                    "OUT OF STOCK",
                    str(stockout_count),
                    f"bg-[{Theme.PRIMARY_LIGHT}]",
                    "text-red-600" if stockout_count else f"text-[{Theme.TEXT_PRIMARY}]",
                )
                self._stat_card("ARCHIVED SKUs", str(archived_count), f"bg-[{Theme.SECONDARY}]", f"text-[{Theme.SECONDARY}]")

            # Menu Catalog Toolbar - Mobile First
            with ui.row().classes(
                f"w-full bg-[{Theme.INPUT_BG}]/60 border border-[{Theme.BORDER}] p-3 rounded-xl "
                "items-center justify-between gap-3 flex-wrap lg:flex-nowrap"
            ):
                with ui.row().classes("items-center gap-3 flex-wrap lg:flex-nowrap flex-1"):
                    search_input = ui.input(
                        placeholder="Search menu items by dish name or description...",
                        value=self._search_query,
                        on_change=self._on_search_change,
                    ).props("outlined dense clearable bg-color=white").classes(
                        "flex-1 min-w-[200px]"
                    )
                    search_input.props('test-tag=search-menu-items-input')
                    station_select = ui.select(
                        options={
                            "ALL": "Station: All",
                            StationType.BROTH.value: "BROTH",
                            StationType.GRILL.value: "GRILL",
                            StationType.ASSEMBLY.value: "ASSEMBLY",
                        },
                        value=self._station_filter,
                        on_change=self._on_station_filter_change,
                    ).props("outlined dense bg-color=white").classes("w-full sm:w-36")
                    station_select.props('test-tag=station-filter-select')
                    state_select = ui.select(
                        options={
                            "ALL": "State: All",
                            MenuItemState.AVAILABLE.value: "AVAILABLE",
                            MenuItemState.OUT_OF_STOCK.value: "OUT OF STOCK",
                            MenuItemState.ARCHIVED.value: "ARCHIVED",
                        },
                        value=self._item_state_filter,
                        on_change=self._on_item_state_filter_change,
                    ).props("outlined dense bg-color=white").classes("w-full sm:w-40")
                    state_select.props('test-tag=item-state-filter-select')

                add_btn = ui.button(
                    "Add Menu Item",
                    icon="add",
                    on_click=lambda b=brand: self._open_create_item_dialog(b),
                ).props("unelevated no-caps color=deep-orange-9").classes(
                    "bg-[#CC4900] text-white rounded-lg font-semibold px-4 h-12"
                ).props('no-caps')
                add_btn.props('test-tag=add-menu-item-button')
                if brand.is_archived:
                    add_btn.disable()

            self._items_container = ui.column().classes(
                "w-full bg-white rounded-xl border border-[#D8E3FB] shadow-sm overflow-hidden"
            )
            self._render_items_table(brand)

    def _stat_card(self, title: str, value: str, strip_cls: str, val_cls: str) -> None:
        with ui.column().classes(
            f"bg-white border border-[{Theme.BORDER}] rounded-xl shadow-sm overflow-hidden gap-0"
        ):
            ui.element("div").classes(f"w-full h-1 {strip_cls}")
            with ui.column().classes("p-4 gap-1"):
                ui.label(title).classes(
                    f"text-xs font-bold tracking-wider text-[{Theme.TEXT_PRIMARY}]/70"
                )
                ui.label(value).classes(f"text-2xl font-extrabold {val_cls}")

    def _render_items_table(self, brand) -> None:
        if self._items_container is None:
            return
        self._items_container.clear()

        state_arg = None if self._item_state_filter == "ALL" else self._item_state_filter
        station_arg = None if self._station_filter == "ALL" else self._station_filter
        items = self.controller.list_menu_items(
            brand_id=brand.brand_id,
            state=state_arg,
            station_type=station_arg,
            include_archived=(self._item_state_filter in {"ALL", MenuItemState.ARCHIVED.value}),
        )

        query = self._search_query.strip().casefold()
        if query:
            items = [
                it
                for it in items
                if query in it.item_name.casefold()
                or query in it.item_description.casefold()
                or query in it.item_id.casefold()
            ]

        with self._items_container:
            # Table header - hidden on mobile, shown on desktop
            with ui.row().classes(
                f"w-full bg-[{Theme.BG_SECONDARY_LIGHT}] border-b border-[{Theme.BORDER}] px-5 py-3 text-xs "
                f"font-bold uppercase tracking-wider text-[{Theme.TEXT_PRIMARY}]/70 sb-desktop-lg flex"
            ):
                ui.label("DISH & DESCRIPTION").classes("flex-1 min-w-[240px]")
                ui.label("STATION").classes("w-28 text-center")
                ui.label("BASE PRICE").classes("w-32 text-right")
                ui.label("AVAILABILITY").classes("w-44 text-center")
                ui.label("ACTIONS").classes("w-20 text-right")

            if not items:
                with ui.column().classes(f"w-full items-center py-10 text-[{Theme.TEXT_PRIMARY}]/70 gap-2"):
                    ui.icon("restaurant_menu").classes(f"text-4xl text-[{Theme.BORDER}]")
                    ui.label("No menu items found for this virtual brand.")
                return

            for item in items:
                is_out_of_stock = item.item_state == MenuItemState.OUT_OF_STOCK
                row_cls = "bg-red-50/30" if is_out_of_stock else f"hover:bg-[{Theme.INPUT_BG}]"

                # Mobile: Card layout
                with ui.column().classes(f"w-full border-b border-[{Theme.BORDER}] sb-mobile-lg"), \
                     ui.column().classes("px-4 py-3 gap-2"), \
                     ui.row().classes("w-full items-start justify-between gap-2"), \
                     ui.column().classes("flex-1 min-w-0 gap-1"):
                    ui.label(item.item_name).classes("text-sm font-bold text-[{Theme.TEXT_PRIMARY}]")
                    ui.label(item.item_description or "No description").classes(
                        f"text-xs text-[{Theme.TEXT_PRIMARY}]/70"
                    )
                    with ui.row().classes("items-center gap-2"):
                        if item.is_archived:
                            ui.label("ARCHIVED").classes(
                                f"px-2.5 py-0.5 rounded-full bg-[{Theme.INPUT_BG}] text-[{Theme.TEXT_PRIMARY}]/70 "
                                "text-xs font-bold"
                            )
                        else:
                            stock_switch = ui.switch(
                                text="Out of Stock" if is_out_of_stock else "In Stock",
                                value=not is_out_of_stock,
                                on_change=lambda e, iid=item.item_id: self._toggle_stockout(
                                    iid, not bool(e.value)
                                ),
                            ).props("dense color=positive")
                            stock_switch.props(f'test-tag=stock-switch-{item.item_id}')
                        with ui.button(icon="more_vert").props(
                            "flat dense round size=sm color=grey-7"
                        ) as menu_btn:
                            menu_btn.props(f'test-tag=item-menu-{item.item_id}')
                            with ui.menu().props("auto-close"):
                                ui.menu_item(
                                    "Edit Menu Item",
                                    on_click=lambda it=item: self._open_edit_item_dialog(it),
                                )
                                ui.separator()
                                if not item.is_archived:
                                    ui.menu_item(
                                        "Archive Menu Item",
                                        on_click=lambda iid=item.item_id: self._deactivate_item(
                                            iid
                                        ),
                                    ).classes("text-red-600")
                                else:
                                    ui.menu_item(
                                        "Restore Menu Item",
                                        on_click=lambda iid=item.item_id: self._activate_item(iid),
                                    ).classes("text-emerald-700")

                    with ui.row().classes("w-full gap-3 flex-wrap text-xs"):
                        station_str = (
                            item.station_type.value
                            if hasattr(item.station_type, "value")
                            else str(item.station_type)
                        )
                        ui.label(station_str).classes(
                            f"px-2.5 py-0.5 rounded bg-[{Theme.BG_SECONDARY_LIGHT}]/40 border border-[{Theme.SECONDARY}]/20 "
                            f"text-[{Theme.SECONDARY}] font-mono font-bold"
                        )
                        ui.label(f"{item.item_base_price:,.0f} ₫").classes(
                            f"font-mono text-sm font-semibold text-[{Theme.TEXT_PRIMARY}]"
                        )

                # Desktop: Table row
                with ui.row().classes(
                    f"w-full px-5 py-3.5 items-center border-b border-[{Theme.BORDER}] {row_cls} sb-desktop-lg flex"
                ):
                    with ui.column().classes("flex-1 min-w-[240px] gap-0"):
                        ui.label(item.item_name).classes(f"text-sm font-bold text-[{Theme.TEXT_PRIMARY}]")
                        ui.label(item.item_description or "No description").classes(
                            f"text-xs text-[{Theme.TEXT_PRIMARY}]/70"
                        )

                    with ui.row().classes("w-28 justify-center"):
                        ui.label(station_str).classes(
                            f"px-2.5 py-0.5 rounded bg-[{Theme.BG_SECONDARY_LIGHT}]/40 border border-[{Theme.SECONDARY}]/20 "
                            f"text-[{Theme.SECONDARY}] text-xs font-mono font-bold"
                        )

                    ui.label(f"{item.item_base_price:,.0f} ₫").classes(
                        f"w-32 text-right font-mono text-sm font-semibold text-[{Theme.TEXT_PRIMARY}]"
                    )

                    with ui.row().classes("w-44 justify-center items-center"):
                        if item.is_archived:
                            ui.label("ARCHIVED").classes(
                                f"px-2.5 py-0.5 rounded-full bg-[{Theme.INPUT_BG}] text-[{Theme.TEXT_PRIMARY}]/70 "
                                "text-xs font-bold"
                            )
                        else:
                            stock_switch = ui.switch(
                                text="Out of Stock" if is_out_of_stock else "In Stock",
                                value=not is_out_of_stock,
                                on_change=lambda e, iid=item.item_id: self._toggle_stockout(
                                    iid, not bool(e.value)
                                ),
                            ).props("dense color=positive")
                            stock_switch.props(f'test-tag=stock-switch-{item.item_id}')

                    with ui.row().classes("w-20 justify-end items-center"), \
                         ui.button(icon="more_vert").props(
                            "flat dense round size=sm color=grey-7"
                        ) as menu_btn:
                            menu_btn.props(f'test-tag=item-menu-{item.item_id}')
                            with ui.menu().props("auto-close"):
                                ui.menu_item(
                                    "Edit Menu Item",
                                    on_click=lambda it=item: self._open_edit_item_dialog(it),
                                )
                                ui.separator()
                                if not item.is_archived:
                                    ui.menu_item(
                                        "Archive Menu Item",
                                        on_click=lambda iid=item.item_id: self._deactivate_item(
                                            iid
                                        ),
                                    ).classes("text-red-600")
                                else:
                                    ui.menu_item(
                                        "Restore Menu Item",
                                        on_click=lambda iid=item.item_id: self._activate_item(iid),
                                    ).classes("text-emerald-700")

    def _open_edit_brand_dialog(self, brand) -> None:
        dialog = ui.dialog()
        with dialog, ui.card().classes("w-full max-w-lg p-0 rounded-xl overflow-hidden"):
            ui.element("div").classes("w-full h-1.5 bg-[#CC4900]")
            with ui.row().classes(
                "w-full px-6 py-4 bg-[#F0F3FF] border-b border-[#D8E3FB] items-center justify-between"
            ):
                ui.label(f"Edit Virtual Brand — {brand.brand_id}").classes(
                    "text-lg font-bold text-[#111C2D]"
                )
                close_btn = ui.button(icon="close", on_click=dialog.close).props("flat round dense color=grey-7")
                close_btn.props('test-tag=close-edit-brand-dialog-button')

            with ui.column().classes("w-full p-6 gap-4"):
                name_in = ui.input("Brand Name *", value=brand.brand_name).props(
                    "outlined dense"
                ).classes("w-full")
                name_in.props('test-tag=edit-brand-name-input')
                cuisine_in = ui.input("Cuisine / Concept *", value=brand.cuisine_type).props(
                    "outlined dense"
                ).classes("w-full")
                cuisine_in.props('test-tag=edit-brand-cuisine-input')
                desc_in = ui.textarea(
                    "Brand Description",
                    value=brand.brand_description or "",
                ).props("outlined dense rows=2").classes("w-full")
                desc_in.props('test-tag=edit-brand-description-input')

            with ui.row().classes(
                "w-full px-6 py-3 bg-[#F0F3FF] border-t border-[#D8E3FB] justify-end gap-2"
            ):
                cancel_btn = ui.button("Cancel", on_click=dialog.close).props("flat no-caps color=grey-7")
                cancel_btn.props('test-tag=cancel-edit-brand-button')
                save_btn = ui.button(
                    "Save Changes",
                    icon="save",
                    on_click=lambda: self._submit_edit_brand(
                        dialog,
                        name_in.value or "",
                        desc_in.value or "",
                        cuisine_in.value or "",
                    ),
                ).props("unelevated no-caps color=deep-orange-9").classes(
                    "bg-[#CC4900] text-white px-4"
                )
                save_btn.props('test-tag=save-edit-brand-button')
        dialog.open()

    def _open_reassign_hub_dialog(self, brand) -> None:
        hub_options = {h.hub_id: f"{h.hub_id}: {h.name}" for h in self.controller.list_hubs()}
        dialog = ui.dialog()
        with dialog, ui.card().classes("w-full max-w-md p-6 gap-4 rounded-xl"):
            ui.label(f"Reassign Hub for {brand.brand_name}").classes("text-lg font-bold text-[#111C2D]")
            hub_in = ui.select(
                options=hub_options,
                value=brand.assigned_hub_id,
                label="Target Cloud Kitchen Hub",
            ).props("outlined dense").classes("w-full")
            hub_in.props('test-tag=reassign-hub-select')
            with ui.row().classes("w-full justify-end gap-2"):
                cancel_btn = ui.button("Cancel", on_click=dialog.close).props("flat no-caps color=grey-7")
                cancel_btn.props('test-tag=cancel-reassign-hub-button')
                reassign_btn = ui.button(
                    "Reassign Hub",
                    on_click=lambda: self._submit_reassign_hub(dialog, hub_in.value),
                ).props("unelevated no-caps color=light-blue-9").classes(
                    "bg-[#006398] text-white"
                )
                reassign_btn.props('test-tag=reassign-hub-button')
        dialog.open()

    def _open_create_item_dialog(self, brand) -> None:
        dialog = ui.dialog()
        with dialog, ui.card().classes("w-full max-w-lg p-0 rounded-xl overflow-hidden"):
            ui.element("div").classes("w-full h-1.5 bg-[#CC4900]")
            with ui.row().classes(
                "w-full px-6 py-4 bg-[#F0F3FF] border-b border-[#D8E3FB] items-center justify-between"
            ):
                ui.label("Add Menu Item").classes("text-lg font-bold text-[#111C2D]")
                close_btn = ui.button(icon="close", on_click=dialog.close).props("flat round dense color=grey-7")
                close_btn.props('test-tag=close-create-item-dialog-button')

            with ui.column().classes("w-full p-6 gap-4"):
                name_in = ui.input("Dish Name *", placeholder="e.g. Phở Bò Đặc Biệt").props(
                    "outlined dense"
                ).classes("w-full")
                name_in.props('test-tag=create-item-name-input')
                desc_in = ui.textarea(
                    "Dish Description",
                    placeholder="Ingredients, broth profile, garnish...",
                ).props("outlined dense rows=2").classes("w-full")
                desc_in.props('test-tag=create-item-description-input')
                with ui.row().classes("w-full gap-3"):
                    station_in = ui.select(
                        options=[s.value for s in StationType],
                        value=StationType.BROTH.value,
                        label="Kitchen Station *",
                    ).props("outlined dense").classes("flex-1")
                    station_in.props('test-tag=create-item-station-select')
                    price_in = ui.number(
                        "Base Price (VND) *",
                        value=65000,
                        min=1000,
                        step=1000,
                    ).props("outlined dense").classes("flex-1")
                    price_in.props('test-tag=create-item-price-input')

            with ui.row().classes(
                "w-full px-6 py-3 bg-[#F0F3FF] border-t border-[#D8E3FB] justify-end gap-2"
            ):
                cancel_btn = ui.button("Cancel", on_click=dialog.close).props("flat no-caps color=grey-7")
                cancel_btn.props('test-tag=cancel-create-item-button')
                create_btn = ui.button(
                    "Add Menu Item",
                    icon="add_circle",
                    on_click=lambda: self._submit_create_item(
                        dialog,
                        name_in.value or "",
                        desc_in.value or "",
                        station_in.value or StationType.BROTH.value,
                        price_in.value or 0,
                    ),
                ).props("unelevated no-caps color=deep-orange-9").classes(
                    "bg-[#CC4900] text-white px-4"
                )
                create_btn.props('test-tag=create-item-button')
        dialog.open()

    def _open_edit_item_dialog(self, item) -> None:
        dialog = ui.dialog()
        with dialog, ui.card().classes("w-full max-w-lg p-0 rounded-xl overflow-hidden"):
            ui.element("div").classes("w-full h-1.5 bg-[#CC4900]")
            with ui.row().classes(
                "w-full px-6 py-4 bg-[#F0F3FF] border-b border-[#D8E3FB] items-center justify-between"
            ):
                ui.label(f"Edit Menu Item — {item.item_id}").classes(
                    "text-lg font-bold text-[#111C2D]"
                )
                close_btn = ui.button(icon="close", on_click=dialog.close).props("flat round dense color=grey-7")
                close_btn.props('test-tag=close-edit-item-dialog-button')

            with ui.column().classes("w-full p-6 gap-4"):
                name_in = ui.input("Dish Name *", value=item.item_name).props(
                    "outlined dense"
                ).classes("w-full")
                name_in.props('test-tag=edit-item-name-input')
                desc_in = ui.textarea(
                    "Dish Description",
                    value=item.item_description,
                ).props("outlined dense rows=2").classes("w-full")
                desc_in.props('test-tag=edit-item-description-input')
                with ui.row().classes("w-full gap-3"):
                    current_station = (
                        item.station_type.value
                        if hasattr(item.station_type, "value")
                        else str(item.station_type)
                    )
                    station_in = ui.select(
                        options=[s.value for s in StationType],
                        value=current_station,
                        label="Kitchen Station *",
                    ).props("outlined dense").classes("flex-1")
                    station_in.props('test-tag=edit-item-station-select')
                    price_in = ui.number(
                        "Base Price (VND) *",
                        value=float(item.item_base_price),
                        min=1000,
                        step=1000,
                    ).props("outlined dense").classes("flex-1")
                    price_in.props('test-tag=edit-item-price-input')

            with ui.row().classes(
                "w-full px-6 py-3 bg-[#F0F3FF] border-t border-[#D8E3FB] justify-end gap-2"
            ):
                cancel_btn = ui.button("Cancel", on_click=dialog.close).props("flat no-caps color=grey-7")
                cancel_btn.props('test-tag=cancel-edit-item-button')
                save_btn = ui.button(
                    "Save Changes",
                    icon="save",
                    on_click=lambda: self._submit_edit_item(
                        dialog,
                        item.item_id,
                        name_in.value or "",
                        desc_in.value or "",
                        station_in.value or current_station,
                        price_in.value or 0,
                    ),
                ).props("unelevated no-caps color=deep-orange-9").classes(
                    "bg-[#CC4900] text-white px-4"
                )
                save_btn.props('test-tag=save-edit-item-button')
        dialog.open()

    def _on_search_change(self, event) -> None:
        self._search_query = str(event.value or "")
        self._render_items_table(self.controller.get_brand(self.brand_id))

    def _on_station_filter_change(self, event) -> None:
        self._station_filter = str(event.value or "ALL")
        self._render_items_table(self.controller.get_brand(self.brand_id))

    def _on_item_state_filter_change(self, event) -> None:
        self._item_state_filter = str(event.value or "ALL")
        self._render_items_table(self.controller.get_brand(self.brand_id))

    def _submit_edit_brand(
        self, dialog, brand_name: str, description: str, cuisine_type: str
    ) -> None:
        try:
            updated = self.controller.update_brand(
                brand_id=self.brand_id,
                brand_name=brand_name,
                brand_description=description.strip() or None,
                cuisine_type=cuisine_type,
            )
            dialog.close()
            ui.notify(f"Updated virtual brand '{updated.brand_name}'.", type="positive")
            self._render_page()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _submit_reassign_hub(self, dialog, new_hub_id: str) -> None:
        try:
            updated = self.controller.reassign_brand_hub(self.brand_id, new_hub_id)
            dialog.close()
            ui.notify(
                f"Reassigned '{updated.brand_name}' to {updated.assigned_hub_id}.",
                type="positive",
            )
            self._render_page()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _deactivate_brand(self) -> None:
        try:
            brand = self.controller.deactivate_brand(self.brand_id)
            ui.notify(
                f"Archived '{brand.brand_name}' and cascaded menu items.",
                type="warning",
            )
            self._render_page()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _activate_brand(self) -> None:
        try:
            brand = self.controller.activate_brand(self.brand_id)
            ui.notify(f"Restored virtual brand '{brand.brand_name}'.", type="positive")
            self._render_page()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _submit_create_item(
        self,
        dialog,
        item_name: str,
        description: str,
        station_type: str,
        base_price: float,
    ) -> None:
        try:
            dto = MenuItemDTO(
                item_name=item_name,
                brand_id=self.brand_id,
                station_type=station_type,
                item_base_price=str(base_price),
                item_description=description,
            )
            created = self.controller.create_menu_item(dto)
            dialog.close()
            ui.notify(f"Added menu item '{created.item_name}'.", type="positive")
            self._render_page()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _submit_edit_item(
        self,
        dialog,
        item_id: str,
        item_name: str,
        description: str,
        station_type: str,
        base_price: float,
    ) -> None:
        try:
            updated = self.controller.update_menu_item(
                item_id=item_id,
                item_name=item_name,
                item_description=description.strip() or None,
                station_type=station_type,
                item_base_price=str(base_price),
            )
            dialog.close()
            ui.notify(f"Updated '{updated.item_name}'.", type="positive")
            self._render_page()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _toggle_stockout(self, item_id: str, is_out_of_stock: bool) -> None:
        try:
            item = self.controller.toggle_item_availability(item_id, is_out_of_stock=is_out_of_stock)
            if is_out_of_stock:
                ui.notify(f"Marked '{item.item_name}' as Out of Stock.", type="warning")
            else:
                ui.notify(f"Restocked '{item.item_name}' — marked AVAILABLE.", type="positive")
            self._render_page()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _deactivate_item(self, item_id: str) -> None:
        try:
            item = self.controller.deactivate_menu_item(item_id)
            ui.notify(f"Archived '{item.item_name}'.", type="warning")
            self._render_page()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _activate_item(self, item_id: str) -> None:
        try:
            item = self.controller.activate_menu_item(item_id)
            ui.notify(f"Restored '{item.item_name}' to AVAILABLE.", type="positive")
            self._render_page()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")
