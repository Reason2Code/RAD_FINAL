"""NiceGUI refactored view for UC #14 Virtual Brand Management using new UI components (author: 524H0006)."""
from __future__ import annotations

from typing import Callable

from nicegui import ui

from ..controllers.brand_dto import BrandDTO
from ..controllers.menu_catalog_controller import MenuCatalogController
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


class BrandManagementView:
    """Refactored presentation class for UC #14 Virtual Brand Directory using new UI components."""

    CUISINE_PRESETS = [
        "Traditional Vietnamese Pho",
        "Street Food & Sandwiches",
        "Broken Rice & Claypot Specialties",
        "Central Vietnamese Noodles",
        "Beverages & Desserts",
    ]

    def __init__(
        self,
        controller: MenuCatalogController,
        on_open_brand: Callable[[str], None] | None = None,
    ):
        self.controller = controller
        self.on_open_brand = on_open_brand
        self._search_query: str = ""
        self._status_filter: str = "ALL"
        self._hub_filter: str = "ALL"
        self._sort_mode: str = "NAME_ASC"
        self._selected_brand_ids: set[str] = set()

        self._kpi_container = None
        self._brands_container = None
        self._batch_bar_container = None
        self._filter_bar: FilterBar | None = None

    def build(self) -> None:
        with ui.column().classes(f"{Theme.CONTAINER} gap-5 py-4"):
            self._build_header()
            self._render_kpis()
            self._build_filter_bar()
            self._brands_container = ui.column().classes(f"w-full")
            self._batch_bar_container = ui.row().classes(
                f"w-full items-center justify-between bg-gray-50 border border-gray-200 "
                f"rounded-xl px-4 py-3 flex-wrap gap-3"
            )
            self._render_brands_table()
            self._render_batch_bar()

    def _open_brand_detail(self, brand_id: str) -> None:
        if self.on_open_brand is not None:
            self.on_open_brand(brand_id)
        else:
            ui.navigate.to(f"/catalog/{brand_id}")

    def _build_header(self) -> None:
        with ui.row().classes(f"w-full items-start justify-between gap-4 flex-wrap {Theme.FLEX_WRAP}"):
            with ui.column().classes("gap-1"):
                ui.label("VIRTUAL BRAND MANAGEMENT").classes(
                    f"{Theme.TEXT_H2} text-[{Theme.TEXT_PRIMARY}] tracking-tight uppercase"
                )
                ui.label(
                    "Manage virtual brands, hub assignments, and menu catalogs"
                ).classes(f"{Theme.TEXT_BODY_SM} text-gray-500")

            with ui.row().classes("items-center gap-2 flex-wrap"):
                export_btn = ui.button(
                    "Export Matrix",
                    icon="file_download",
                    on_click=self._open_export_summary,
                ).props("outline no-caps").classes(
                    f"{Theme.get_button_classes('outline', 'md')} border-[{Theme.BORDER}] bg-[{Theme.INPUT_BG}] text-[{Theme.TEXT_PRIMARY}]"
                )
                export_btn.props('test-tag=export-matrix-button')
                add_brand_btn = ui.button(
                    "Add Virtual Brand",
                    icon="add_circle",
                    on_click=self._open_create_brand_dialog,
                ).props("unelevated no-caps").classes(
                    f"{Theme.get_button_classes('primary', 'md')}"
                )
                add_brand_btn.props('test-tag=add-virtual-brand-button')

    def _build_filter_bar(self) -> None:
        """Build the filter bar using the new FilterBar component."""
        hub_options = self._hub_filter_options()

        self._filter_bar = FilterBar(
            variant='uc14',
            search_placeholder="Search virtual brands by name, cuisine, or ID...",
            search_width="flex-1 min-w-[200px]",
            on_search=self._on_search_change,
            on_filter_change=self._on_filter_change,
            filters=[
                {
                    'key': 'status',
                    'type': 'select',
                    'label': 'Status',
                    'placeholder': 'Status: All',
                    'options': {
                        "ALL": "Status: All (Active/Inactive)",
                        "ACTIVE": "Status: Active Only",
                        "ARCHIVED": "Status: Inactive Only",
                    },
                    'value': self._status_filter,
                    'width': 'w-full sm:w-56',
                },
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
                    'key': 'sort',
                    'type': 'select',
                    'label': 'Sort',
                    'placeholder': 'Sort: Name (A-Z)',
                    'options': {
                        "NAME_ASC": "Sort: Name (A-Z)",
                        "NAME_DESC": "Sort: Name (Z-A)",
                        "SKU_DESC": "Sort: SKU Count (High to Low)",
                    },
                    'value': self._sort_mode,
                    'width': 'w-full sm:w-52',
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

    def _hub_lookup(self) -> dict[str, object]:
        return {hub.hub_id: hub for hub in self.controller.list_hubs()}

    def _brand_code(self, brand_name: str, brand_id: str) -> str:
        words = [w[0].upper() for w in brand_name.split() if w and w[0].isalnum()]
        if len(words) >= 3:
            return "".join(words[:3])
        cleaned = "".join(ch.upper() for ch in brand_name if ch.isalnum())
        return (cleaned[:3] or brand_id[:3]).upper()

    def _filtered_brands(self) -> list:
        hub_arg = None if self._hub_filter == "ALL" else self._hub_filter
        brands = self.controller.list_brands(hub_id=hub_arg, include_archived=True)

        if self._status_filter == "ACTIVE":
            brands = [b for b in brands if not b.is_archived]
        elif self._status_filter == "ARCHIVED":
            brands = [b for b in brands if b.is_archived]

        query = self._search_query.strip().casefold()
        if query:
            brands = [
                b
                for b in brands
                if query in b.brand_name.casefold()
                or query in b.cuisine_type.casefold()
                or query in b.brand_id.casefold()
                or (b.brand_description and query in b.brand_description.casefold())
            ]

        all_items = self.controller.list_menu_items(include_archived=True)
        counts: dict[str, int] = {}
        for item in all_items:
            if not item.is_archived:
                counts[item.brand_id] = counts.get(item.brand_id, 0) + 1

        if self._sort_mode == "NAME_DESC":
            brands.sort(key=lambda b: b.brand_name.casefold(), reverse=True)
        elif self._sort_mode == "SKU_DESC":
            brands.sort(key=lambda b: counts.get(b.brand_id, 0), reverse=True)
        else:
            brands.sort(key=lambda b: b.brand_name.casefold())
        return brands

    def _render_kpis(self) -> None:
        all_brands = self.controller.list_brands(include_archived=True)
        active_items = self.controller.list_menu_items(include_archived=False)
        hubs = self.controller.list_hubs()

        kpi_data = [
            {
                "title": "REGISTERED BRANDS",
                "value": str(len(all_brands)),
                "subtitle": "RECORDS",
                "color": "primary",
                "icon": "storefront",
            },
            {
                "title": "ACTIVE VIRTUAL MENUS",
                "value": str(len(active_items)),
                "subtitle": "SKUs IN SERVICE",
                "color": "primary",
                "icon": "restaurant_menu",
            },
            {
                "title": "INTEGRATED HUBS",
                "value": str(len(hubs)),
                "subtitle": "FACILITIES",
                "color": "secondary",
                "icon": "hub",
            },
        ]

        with ui.element("div").classes(
            f"w-full {Theme.GRID_COLS_1} {Theme.GRID_COLS_2} {Theme.GRID_COLS_3} {Theme.GRID_GAP} items-stretch"
        ):
            for kpi in kpi_data:
                MetricCard(
                    title=kpi["title"],
                    value=kpi["value"],
                    subtitle=kpi["subtitle"],
                    icon=kpi["icon"],
                    variant='uc14',
                    color=kpi["color"],
                ).build()

    def _render_brands_table(self) -> None:
        if self._brands_container is None:
            return
        self._brands_container.clear()

        brands = self._filtered_brands()
        hub_map = self._hub_lookup()
        all_items = self.controller.list_menu_items(include_archived=False)
        item_counts: dict[str, int] = {}
        for item in all_items:
            item_counts[item.brand_id] = item_counts.get(item.brand_id, 0) + 1

        with self._brands_container:
            if not brands:
                with ui.column().classes(f"w-full items-center py-10 text-gray-500 gap-2"):
                    ui.icon("storefront").classes("text-4xl text-gray-300")
                    ui.label("No virtual brands match the current filters.")
                return

            # Desktop table
            columns = DataTableColumns.brand_management()
            rows = []
            for brand in brands:
                code = self._brand_code(brand.brand_name, brand.brand_id)
                hub = hub_map.get(brand.assigned_hub_id)
                hub_label = (
                    f"{brand.assigned_hub_id} ({hub.district})"
                    if hub is not None
                    else brand.assigned_hub_id
                )
                active_count = item_counts.get(brand.brand_id, 0)
                is_selected = brand.brand_id in self._selected_brand_ids

                # Status badge
                status_badge = StatusBadge.create(
                    'active' if not brand.is_archived else 'inactive',
                    variant='uc14',
                    size='md',
                )

                rows.append({
                    'id': brand.brand_id,
                    'select': is_selected,
                    'name': brand.brand_name,
                    'id': brand.brand_id,
                    'category': brand.cuisine_type,
                    'hub': hub_label,
                    'items': f"{active_count} {'Item' if active_count == 1 else 'Items'}",
                    'status': 'active' if not brand.is_archived else 'inactive',
                    'actions': brand.brand_id,
                })

            # Use ResponsiveDataTable for mobile cards / desktop table
            def render_desktop_row(row: dict, container: ui.element) -> None:
                """Render a desktop table row with custom cells."""
                pass  # Handled by table slots

            def render_mobile_card(row: dict, container: ui.element) -> None:
                """Render a mobile card for a brand."""
                brand_id = row['id']
                brand = next((b for b in brands if b.brand_id == brand_id), None)
                if not brand:
                    return

                code = self._brand_code(brand.brand_name, brand.brand_id)
                hub = hub_map.get(brand.assigned_hub_id)
                hub_label = (
                    f"{brand.assigned_hub_id} ({hub.district})"
                    if hub is not None
                    else brand.assigned_hub_id
                )
                active_count = item_counts.get(brand.brand_id, 0)
                is_selected = brand.brand_id in self._selected_brand_ids

                with ui.row().classes("w-full px-4 py-3 items-start gap-3"):
                    checkbox = ui.checkbox(
                        value=is_selected,
                        on_change=lambda e, bid=brand_id: self._toggle_brand_selection(bid, bool(e.value)),
                    ).classes("w-8 shrink-0 mt-1")
                    checkbox.props(f'test-tag=brand-checkbox-{brand_id}')

                    with ui.column().classes("flex-1 min-w-0 gap-1"):
                        brand_name_btn = ui.button(
                            brand.brand_name,
                            on_click=lambda bid=brand_id: self._open_brand_detail(bid),
                        ).props("flat dense no-caps").classes(
                            f"text-sm font-bold leading-tight p-0 min-h-0 text-left text-[{Theme.TEXT_PRIMARY}]"
                        )
                        brand_name_btn.props(f'test-tag=brand-name-{brand_id}')
                        ui.label(f"ID: {brand.brand_id}").classes(
                            f"text-xs font-mono text-[{Theme.TEXT_MUTED}]"
                        )
                        with ui.row().classes("gap-2 flex-wrap"):
                            ui.label(code).classes(
                                f"px-2 py-1 rounded bg-[{Theme.INPUT_BG}] text-[{Theme.TEXT_PRIMARY}] text-xs "
                                "font-mono font-bold tracking-wider"
                            )
                            ui.label(brand.cuisine_type).classes(
                                f"text-sm font-medium text-[{Theme.TEXT_PRIMARY}] leading-tight"
                            )
                        if brand.brand_description:
                            ui.label(brand.brand_description).classes(
                                f"text-xs text-[{Theme.TEXT_MUTED}] truncate"
                            )
                        with ui.row().classes("gap-2 flex-wrap items-center"):
                            with ui.row().classes(
                                f"items-center gap-1 px-2.5 py-1 rounded-full bg-[{Theme.SECONDARY}]/10 "
                                f"border border-[{Theme.SECONDARY}]/20 text-[{Theme.SECONDARY}] text-xs font-semibold"
                            ):
                                ui.icon("location_on").classes("text-xs")
                                ui.label(hub_label)
                            badge_text = f"{active_count} {'Item' if active_count == 1 else 'Items'}"
                        open_detail_btn = ui.button(
                            badge_text,
                            icon="open_in_new",
                            on_click=lambda bid=brand_id: self._open_brand_detail(bid),
                        ).props("flat dense no-caps size=sm").classes(
                            f"px-2.5 py-0.5 rounded-full bg-[{Theme.INPUT_BG}] text-[{Theme.PRIMARY_LIGHT}] text-xs font-semibold"
                        ).tooltip("Open Brand Detail & Menu Items")
                        open_detail_btn.props(f'test-tag=open-brand-detail-{brand_id}')
                        StatusBadge.create(
                            'active' if not brand.is_archived else 'inactive',
                            variant='uc14',
                            size='md',
                        )
                    with ui.row().classes("w-full justify-end items-center"):
                        with ui.button(icon="more_vert").props(
                            "flat dense round size=sm"
                        ) as menu_btn:
                            menu_btn.props(f'test-tag=brand-menu-{brand_id}')
                            with ui.menu().props("auto-close"):
                                ui.menu_item(
                                    "Manage Menu Items",
                                    on_click=lambda bid=brand_id: self._open_brand_detail(bid),
                                )
                                ui.menu_item(
                                    "Edit Brand",
                                    on_click=lambda b=brand: self._open_edit_brand_dialog(b),
                                )
                                ui.menu_item(
                                    "Reassign Hub",
                                    on_click=lambda b=brand: self._open_reassign_hub_dialog(b),
                                )
                                ui.separator()
                                if not brand.is_archived:
                                    ui.menu_item(
                                        "Archive Brand",
                                        on_click=lambda bid=brand_id: self._deactivate_brand(bid),
                                    ).classes("text-red-600")
                                else:
                                    ui.menu_item(
                                        "Restore Brand",
                                        on_click=lambda bid=brand_id: self._activate_brand(bid),
                                    ).classes("text-emerald-700")

            # Build responsive table
            responsive_table = ResponsiveDataTable(
                columns=columns,
                rows=rows,
                row_renderer=render_desktop_row,
                card_renderer=render_mobile_card,
                empty_message="No virtual brands match the current filters.",
            )
            responsive_table.build()

    def _render_batch_bar(self) -> None:
        if self._batch_bar_container is None:
            return
        self._batch_bar_container.clear()

        selected_count = len(self._selected_brand_ids)
        total_visible = len(self._filtered_brands())
        total_all = len(self.controller.list_brands(include_archived=True))

        with self._batch_bar_container:
            with ui.row().classes("items-center gap-2 flex-wrap"):
                ui.label("BATCH OP:").classes(
                    f"{Theme.TEXT_CAPTION} font-bold uppercase tracking-wider text-[{Theme.TEXT_MUTED}]"
                )
                deactivate_btn = ui.button(
                    f"Deactivate Selected ({selected_count})",
                    icon="block",
                    on_click=self._batch_deactivate_brands,
                ).props("outline dense no-caps").classes(
                    f"{Theme.get_button_classes('outline', 'sm')} text-red-600"
                )
                deactivate_btn.props('test-tag=batch-deactivate-button')
                assign_hub_btn = ui.button(
                    "Assign to Hub",
                    icon="swap_horiz",
                    on_click=self._open_batch_reassign_dialog,
                ).props("outline dense no-caps").classes(
                    f"{Theme.get_button_classes('outline', 'sm')} text-[{Theme.SECONDARY}]"
                )
                assign_hub_btn.props('test-tag=batch-assign-hub-button')
                activate_btn = ui.button(
                    "Activate Selected",
                    icon="check_circle",
                    on_click=self._batch_activate_brands,
                ).props("outline dense no-caps").classes(
                    f"{Theme.get_button_classes('outline', 'sm')} text-emerald-600"
                )
                activate_btn.props('test-tag=batch-activate-button')

            ui.label(f"Showing {total_visible} of {total_all} brands").classes(
                f"{Theme.TEXT_BODY_SM} font-medium text-[{Theme.TEXT_MUTED}]"
            )

    def _open_create_brand_dialog(self) -> None:
        hubs = self.controller.list_hubs()
        hub_options = {
            h.hub_id: f"{h.hub_id}: {h.name} ({h.utilization() * 100:.0f}% Load)"
            for h in hubs
        }
        default_hub = hubs[0].hub_id if hubs else None

        with ModalBase(
            title="Add New Virtual Brand",
            subtitle="Cloud kitchen routing & platform distribution",
            width="580px",
        ) as modal:
            with ui.column().classes("w-full p-6 gap-4"):
                name_in = ui.input("Brand Name *", placeholder="e.g. Bếp Cô Ba").props(
                    "outlined dense"
                ).classes(f"w-full {Theme.get_input_classes('md')}")
                name_in.props('test-tag=create-brand-name-input')
                cuisine_in = ui.select(
                    options=self.CUISINE_PRESETS,
                    value=self.CUISINE_PRESETS[0],
                    label="Cuisine / Concept *",
                    with_input=True,
                ).props("outlined dense").classes(f"w-full {Theme.get_input_classes('md')}")
                cuisine_in.props('test-tag=create-brand-cuisine-select')
                desc_in = ui.textarea(
                    "Brand Description",
                    placeholder="Signature menu concept and prep focus...",
                ).props("outlined dense rows=2").classes(f"w-full {Theme.get_input_classes('md')}")
                desc_in.props('test-tag=create-brand-description-input')
                hub_in = ui.select(
                    options=hub_options,
                    value=default_hub,
                    label="Target Hub * (single-hub assignment)",
                ).props("outlined dense").classes(f"w-full {Theme.get_input_classes('md')}")
                hub_in.props('test-tag=create-brand-hub-select')

            with ui.row().classes("w-full justify-end gap-2 mt-4"):
                cancel_create_btn = ui.button("Cancel", on_click=modal.close).props("flat no-caps").classes(
                    f"{Theme.get_button_classes('ghost', 'md')}"
                )
                cancel_create_btn.props('test-tag=cancel-create-brand-button')
                create_brand_btn = ui.button(
                    "Create Brand",
                    icon="add_circle",
                    on_click=lambda: self._submit_create_brand(
                        modal,
                        name_in.value or "",
                        hub_in.value or "",
                        cuisine_in.value or "",
                        desc_in.value or "",
                    ),
                ).props("unelevated no-caps").classes(
                    f"{Theme.get_button_classes('primary', 'md')}"
                )
                create_brand_btn.props('test-tag=create-brand-button')
        modal.open()

    def _open_edit_brand_dialog(self, brand) -> None:
        with ModalBase(
            title=f"Edit Virtual Brand — {brand.brand_id}",
            width="580px",
        ) as modal:
            with ui.column().classes("w-full p-6 gap-4"):
                name_in = ui.input("Brand Name *", value=brand.brand_name).props(
                    "outlined dense"
                ).classes(f"w-full {Theme.get_input_classes('md')}")
                name_in.props('test-tag=edit-brand-name-input')
                cuisine_in = ui.input("Cuisine / Concept *", value=brand.cuisine_type).props(
                    "outlined dense"
                ).classes(f"w-full {Theme.get_input_classes('md')}")
                cuisine_in.props('test-tag=edit-brand-cuisine-input')
                desc_in = ui.textarea(
                    "Brand Description",
                    value=brand.brand_description or "",
                ).props("outlined dense rows=2").classes(f"w-full {Theme.get_input_classes('md')}")
                desc_in.props('test-tag=edit-brand-description-input')

            with ui.row().classes("w-full justify-end gap-2 mt-4"):
                cancel_edit_btn = ui.button("Cancel", on_click=modal.close).props("flat no-caps").classes(
                    f"{Theme.get_button_classes('ghost', 'md')}"
                )
                cancel_edit_btn.props('test-tag=cancel-edit-brand-button')
                save_edit_btn = ui.button(
                    "Save Changes",
                    icon="save",
                    on_click=lambda: self._submit_edit_brand(
                        modal,
                        brand.brand_id,
                        name_in.value or "",
                        desc_in.value or "",
                        cuisine_in.value or "",
                    ),
                ).props("unelevated no-caps").classes(
                    f"{Theme.get_button_classes('primary', 'md')}"
                )
                save_edit_btn.props('test-tag=save-edit-brand-button')
        modal.open()

    def _open_reassign_hub_dialog(self, brand) -> None:
        hub_options = {h.hub_id: f"{h.hub_id}: {h.name}" for h in self.controller.list_hubs()}
        with ModalBase(
            title=f"Reassign Hub for {brand.brand_name}",
            width="500px",
        ) as modal:
            hub_in = ui.select(
                options=hub_options,
                value=brand.assigned_hub_id,
                label="Target Cloud Kitchen Hub",
            ).props("outlined dense").classes(f"w-full {Theme.get_input_classes('md')}")
            hub_in.props('test-tag=reassign-hub-select')
            with ui.row().classes("w-full justify-end gap-2 mt-4"):
                cancel_reassign_btn = ui.button("Cancel", on_click=modal.close).props("flat no-caps").classes(
                    f"{Theme.get_button_classes('ghost', 'md')}"
                )
                cancel_reassign_btn.props('test-tag=cancel-reassign-hub-button')
                reassign_hub_btn = ui.button(
                    "Reassign Hub",
                    on_click=lambda: self._submit_reassign_hub(modal, brand.brand_id, hub_in.value),
                ).props("unelevated no-caps").classes(
                    f"{Theme.get_button_classes('secondary', 'md')}"
                )
                reassign_hub_btn.props('test-tag=reassign-hub-button')
        modal.open()

    def _open_batch_reassign_dialog(self) -> None:
        if not self._selected_brand_ids:
            ui.notify("Select at least one virtual brand first.", type="warning")
            return
        hub_options = {h.hub_id: f"{h.hub_id}: {h.name}" for h in self.controller.list_hubs()}
        default_hub = next(iter(hub_options), None)
        with ModalBase(
            title=f"Assign {len(self._selected_brand_ids)} Selected Brand(s) to Hub",
            width="500px",
        ) as modal:
            hub_in = ui.select(
                options=hub_options,
                value=default_hub,
                label="Target Cloud Kitchen Hub",
            ).props("outlined dense").classes(f"w-full {Theme.get_input_classes('md')}")
            hub_in.props('test-tag=batch-reassign-hub-select')
            with ui.row().classes("w-full justify-end gap-2 mt-4"):
                cancel_batch_reassign_btn = ui.button("Cancel", on_click=modal.close).props("flat no-caps").classes(
                    f"{Theme.get_button_classes('ghost', 'md')}"
                )
                cancel_batch_reassign_btn.props('test-tag=cancel-batch-reassign-button')
                apply_batch_reassign_btn = ui.button(
                    "Apply Reassignment",
                    on_click=lambda: self._batch_reassign_hub(modal, hub_in.value),
                ).props("unelevated no-caps").classes(
                    f"{Theme.get_button_classes('secondary', 'md')}"
                )
                apply_batch_reassign_btn.props('test-tag=apply-batch-reassign-button')
        modal.open()

    def _open_export_summary(self) -> None:
        brands = self._filtered_brands()
        items = self.controller.list_menu_items(include_archived=False)
        ui.notify(
            f"Exported catalog matrix: {len(brands)} virtual brands, {len(items)} active SKUs.",
            type="info",
        )

    def _on_search_change(self, value: str) -> None:
        self._search_query = value
        self._render_brands_table()
        self._render_batch_bar()

    def _on_filter_change(self, key: str, value: str) -> None:
        if key == 'status':
            self._status_filter = value
        elif key == 'hub':
            self._hub_filter = value
        elif key == 'sort':
            self._sort_mode = value
        self._render_brands_table()
        self._render_batch_bar()

    def _reset_filters(self) -> None:
        self._search_query = ""
        self._status_filter = "ALL"
        self._hub_filter = "ALL"
        self._sort_mode = "NAME_ASC"
        if self._filter_bar:
            self._filter_bar.set_search_value("")
            self._filter_bar.set_filter_value('status', "ALL")
            self._filter_bar.set_filter_value('hub', "ALL")
            self._filter_bar.set_filter_value('sort', "NAME_ASC")
        self._render_brands_table()
        self._render_batch_bar()

    def _toggle_brand_selection(self, brand_id: str, checked: bool) -> None:
        if checked:
            self._selected_brand_ids.add(brand_id)
        else:
            self._selected_brand_ids.discard(brand_id)
        self._render_batch_bar()

    def _submit_create_brand(
        self, modal, brand_name: str, hub_id: str, cuisine_type: str, description: str
    ) -> None:
        try:
            dto = BrandDTO(
                brand_name=brand_name,
                hub_id=hub_id,
                cuisine_type=cuisine_type,
                brand_description=description.strip() or None,
            )
            created = self.controller.create_brand(dto)
            modal.close()
            ui.notify(f"Virtual brand '{created.brand_name}' created.", type="positive")
            self._render_brands_table()
            self._render_batch_bar()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _submit_edit_brand(
        self, modal, brand_id: str, brand_name: str, description: str, cuisine_type: str
    ) -> None:
        try:
            updated = self.controller.update_brand(
                brand_id=brand_id,
                brand_name=brand_name,
                brand_description=description.strip() or None,
                cuisine_type=cuisine_type,
            )
            modal.close()
            ui.notify(f"Updated virtual brand '{updated.brand_name}'.", type="positive")
            self._render_brands_table()
            self._render_batch_bar()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _submit_reassign_hub(self, modal, brand_id: str, new_hub_id: str) -> None:
        try:
            updated = self.controller.reassign_brand_hub(brand_id, new_hub_id)
            modal.close()
            ui.notify(
                f"Reassigned '{updated.brand_name}' to {updated.assigned_hub_id}.",
                type="positive",
            )
            self._render_brands_table()
            self._render_batch_bar()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _deactivate_brand(self, brand_id: str) -> None:
        try:
            brand = self.controller.deactivate_brand(brand_id)
            ui.notify(
                f"Archived '{brand.brand_name}' and cascaded menu items.",
                type="warning",
            )
            self._render_brands_table()
            self._render_batch_bar()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _activate_brand(self, brand_id: str) -> None:
        try:
            brand = self.controller.activate_brand(brand_id)
            ui.notify(f"Restored virtual brand '{brand.brand_name}'.", type="positive")
            self._render_brands_table()
            self._render_batch_bar()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _batch_deactivate_brands(self) -> None:
        for brand_id in self._selected_brand_ids:
            try:
                self.controller.deactivate_brand(brand_id)
            except ValueError:
                pass
        self._selected_brand_ids.clear()
        ui.notify(f"Deactivated {len(self._selected_brand_ids)} brand(s).", type="warning")
        self._render_brands_table()
        self._render_batch_bar()

    def _batch_activate_brands(self) -> None:
        for brand_id in self._selected_brand_ids:
            try:
                self.controller.activate_brand(brand_id)
            except ValueError:
                pass
        self._selected_brand_ids.clear()
        ui.notify(f"Activated {len(self._selected_brand_ids)} brand(s).", type="positive")
        self._render_brands_table()
        self._render_batch_bar()

    def _batch_reassign_hub(self, modal, hub_id: str) -> None:
        for brand_id in self._selected_brand_ids:
            try:
                self.controller.reassign_brand_hub(brand_id, hub_id)
            except ValueError:
                pass
        self._selected_brand_ids.clear()
        modal.close()
        ui.notify(f"Reassigned brands to {hub_id}.", type="positive")
        self._render_brands_table()
        self._render_batch_bar()