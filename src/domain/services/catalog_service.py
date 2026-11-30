"""Catalog management domain service for UC #14 (author: 524H0006)."""
from __future__ import annotations

from decimal import Decimal

from ..entities.catalog_enums import MenuItemState, StationType, DiscountType
from ..entities.hub import Hub
from ..entities.menu_item import MenuItem
from ..entities.money import money
from ..entities.virtual_brand import VirtualBrand


class CatalogService:
    """Application-independent business rules for UC #14: Manage Brands & Menu Catalog."""

    def __init__(
        self,
        brand_repository,
        menu_item_repository,
        hub_repository,
        legacy_menu_repository=None,
    ):
        self.brand_repository = brand_repository
        self.menu_item_repository = menu_item_repository
        self.hub_repository = hub_repository
        self.legacy_menu_repository = legacy_menu_repository

    def list_hubs(self) -> list[Hub]:
        return list(self.hub_repository.hubs.values())

    def create_brand(
        self,
        brand_name: str,
        assigned_hub_id: str,
        cuisine_type: str,
        brand_description: str | None = None,
    ) -> VirtualBrand:
        cleaned_name = brand_name.strip()
        cleaned_cuisine = cuisine_type.strip()
        if not cleaned_name:
            raise ValueError("Brand name cannot be empty.")
        if not cleaned_cuisine:
            raise ValueError("Cuisine type cannot be empty.")

        hub = self._require_hub(assigned_hub_id)
        self._assert_unique_brand_name_in_hub(cleaned_name, hub.hub_id)

        brand = VirtualBrand(
            brand_name=cleaned_name,
            assigned_hub_id=hub.hub_id,
            cuisine_type=cleaned_cuisine,
            brand_description=brand_description.strip() if brand_description else None,
        )
        self.brand_repository.save(brand)
        return brand

    def get_brand(self, brand_id: str) -> VirtualBrand:
        return self._require_brand(brand_id)

    def list_brands(
        self,
        hub_id: str | None = None,
        include_archived: bool = False,
    ) -> list[VirtualBrand]:
        if hub_id is not None:
            return self.brand_repository.list_by_hub_id(hub_id, include_archived=include_archived)
        return self.brand_repository.list_all(include_archived=include_archived)

    def update_brand(
        self,
        brand_id: str,
        brand_name: str | None = None,
        brand_description: str | None = None,
        cuisine_type: str | None = None,
    ) -> VirtualBrand:
        brand = self._require_brand(brand_id)
        if brand_name is not None and brand_name.strip():
            self._assert_unique_brand_name_in_hub(
                brand_name.strip(),
                brand.assigned_hub_id,
                exclude_brand_id=brand.brand_id,
            )
        brand.update_details(
            brand_name=brand_name,
            brand_description=brand_description,
            cuisine_type=cuisine_type,
        )
        self.brand_repository.save(brand)
        return brand

    def reassign_brand_hub(self, brand_id: str, new_hub_id: str) -> VirtualBrand:
        brand = self._require_brand(brand_id)
        if brand.is_archived:
            raise ValueError("Cannot reassign hub for an archived brand.")
        hub = self._require_hub(new_hub_id)
        self._assert_unique_brand_name_in_hub(
            brand.brand_name,
            hub.hub_id,
            exclude_brand_id=brand.brand_id,
        )
        brand.assign_to_hub(hub.hub_id)
        self.brand_repository.save(brand)

        if self.legacy_menu_repository is not None:
            for item in self.menu_item_repository.filter(brand_id=brand.brand_id, include_archived=True):
                self.legacy_menu_repository.item_to_hub[item.item_id] = hub.hub_id
        return brand

    def deactivate_brand(self, brand_id: str) -> VirtualBrand:
        """Soft-delete brand and cascade deactivation to its active menu items."""
        brand = self._require_brand(brand_id)
        brand.deactivate()
        self.brand_repository.save(brand)

        for item in self.menu_item_repository.filter(brand_id=brand.brand_id):
            item.deactivate()
            self.menu_item_repository.save(item)
        return brand

    def activate_brand(self, brand_id: str) -> VirtualBrand:
        brand = self._require_brand(brand_id)
        self._require_hub(brand.assigned_hub_id)
        brand.activate()
        self.brand_repository.save(brand)
        return brand

    def create_menu_item(
        self,
        brand_id: str,
        item_name: str,
        item_description: str,
        station_type: StationType,
        item_base_price: Decimal | int | str,
    ) -> MenuItem:
        brand = self._require_active_brand(brand_id)
        cleaned_name = item_name.strip()
        if not cleaned_name:
            raise ValueError("Item name cannot be empty.")

        normalized_price = money(item_base_price)
        if normalized_price <= 0:
            raise ValueError("Item base price must be greater than 0.")

        self._assert_unique_item_name_in_brand(cleaned_name, brand.brand_id)

        item = MenuItem(
            item_name=cleaned_name,
            item_description=item_description.strip(),
            brand_id=brand.brand_id,
            station_type=station_type,
            item_base_price=normalized_price,
        )
        self.menu_item_repository.save(item)
        if self.legacy_menu_repository is not None:
            self.legacy_menu_repository.item_to_hub[item.item_id] = brand.assigned_hub_id
        return item

    def get_menu_item(self, item_id: str) -> MenuItem:
        return self._require_menu_item(item_id)

    def list_menu_items(
        self,
        brand_id: str | None = None,
        state: MenuItemState | None = None,
        station_type: StationType | None = None,
        include_archived: bool = False,
    ) -> list[MenuItem]:
        if brand_id is None and state is None and station_type is None:
            return self.menu_item_repository.list_all(include_archived=include_archived)
        return self.menu_item_repository.filter(
            brand_id=brand_id,
            state=state,
            station_type=station_type,
            include_archived=include_archived,
        )

    def update_menu_item(
        self,
        item_id: str,
        item_name: str | None = None,
        item_description: str | None = None,
        station_type: StationType | None = None,
        item_base_price: Decimal | int | str | None = None,
    ) -> MenuItem:
        item = self._require_menu_item(item_id)
        self._require_active_brand(item.brand_id)

        if item_name is not None and item_name.strip():
            self._assert_unique_item_name_in_brand(
                item_name.strip(),
                item.brand_id,
                exclude_item_id=item.item_id,
            )

        normalized_price = money(item_base_price) if item_base_price is not None else None
        item.update_details(
            item_name=item_name,
            item_description=item_description,
            station_type=station_type,
            item_base_price=normalized_price,
        )
        self.menu_item_repository.save(item)
        return item

    def toggle_item_availability(self, item_id: str, is_out_of_stock: bool) -> MenuItem:
        """Toggle real-time stockout badge (AVAILABLE <-> OUT_OF_STOCK) per US-18 & A-06."""
        item = self._require_menu_item(item_id)
        self._require_active_brand(item.brand_id)
        item.toggle_availability(is_out_of_stock=is_out_of_stock)
        self.menu_item_repository.save(item)
        return item

    def deactivate_menu_item(self, item_id: str) -> MenuItem:
        item = self._require_menu_item(item_id)
        item.deactivate()
        self.menu_item_repository.save(item)
        return item

    def activate_menu_item(self, item_id: str) -> MenuItem:
        item = self._require_menu_item(item_id)
        self._require_active_brand(item.brand_id)
        item.activate()
        self.menu_item_repository.save(item)
        return item


    def _require_hub(self, hub_id: str) -> Hub:
        hub = self.hub_repository.find_by_id(hub_id)
        if hub is None:
            raise ValueError(f"Hub '{hub_id}' not found.")
        return hub

    def _require_brand(self, brand_id: str) -> VirtualBrand:
        brand = self.brand_repository.find_by_id(brand_id)
        if brand is None:
            raise ValueError(f"Virtual brand '{brand_id}' not found.")
        return brand

    def _require_active_brand(self, brand_id: str) -> VirtualBrand:
        brand = self._require_brand(brand_id)
        if brand.is_archived:
            raise ValueError(f"Virtual brand '{brand_id}' is archived.")
        return brand

    def _require_menu_item(self, item_id: str) -> MenuItem:
        item = self.menu_item_repository.find_by_id(item_id)
        if item is None:
            raise ValueError(f"Menu item '{item_id}' not found.")
        return item

    def _assert_unique_brand_name_in_hub(
        self,
        brand_name: str,
        hub_id: str,
        exclude_brand_id: str | None = None,
    ) -> None:
        normalized = brand_name.casefold()
        for existing in self.brand_repository.list_by_hub_id(hub_id, include_archived=False):
            if existing.brand_id != exclude_brand_id and existing.brand_name.casefold() == normalized:
                raise ValueError(f"Brand '{brand_name}' already exists in hub '{hub_id}'.")

    def _assert_unique_item_name_in_brand(
        self,
        item_name: str,
        brand_id: str,
        exclude_item_id: str | None = None,
    ) -> None:
        normalized = item_name.casefold()
        for existing in self.menu_item_repository.filter(brand_id=brand_id, include_archived=False):
            if existing.item_id != exclude_item_id and existing.item_name.casefold() == normalized:
                raise ValueError(f"Menu item '{item_name}' already exists in this brand.")
