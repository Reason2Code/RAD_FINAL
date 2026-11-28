"""Brand and menu catalog management controller (UC #14, author: 524H0006)."""
from __future__ import annotations

from decimal import Decimal

from ..domain.entities.catalog_enums import MenuItemState, StationType
from ..domain.entities.hub import Hub
from ..domain.entities.menu_item import MenuItem
from ..domain.entities.virtual_brand import VirtualBrand
from ..domain.services.catalog_service import CatalogService
from .brand_dto import BrandDTO
from .menu_item_dto import MenuItemDTO


class MenuCatalogController:
    """Use-case façade for UC #14: Manage Brands and Menu Catalog (CRUD)."""

    def __init__(self, service: CatalogService):
        self.service = service

    """I do not know if there're any hub service on anyone part so I will just let this here"""
    def list_hubs(self) -> list[Hub]:
        return list(self.service.hub_repository.hubs.values())

    def create_brand(self, dto: BrandDTO) -> VirtualBrand:
        return self.service.create_brand(
            brand_name=dto.brand_name,
            assigned_hub_id=dto.hub_id,
            cuisine_type=dto.cuisine_type,
            brand_description=dto.brand_description,
        )

    def get_brand(self, brand_id: str) -> VirtualBrand:
        return self.service.get_brand(brand_id)

    def list_brands(
        self,
        hub_id: str | None = None,
        include_archived: bool = False,
    ) -> list[VirtualBrand]:
        return self.service.list_brands(hub_id=hub_id, include_archived=include_archived)

    def update_brand(
        self,
        brand_id: str,
        brand_name: str | None = None,
        brand_description: str | None = None,
        cuisine_type: str | None = None,
    ) -> VirtualBrand:
        return self.service.update_brand(
            brand_id=brand_id,
            brand_name=brand_name,
            brand_description=brand_description,
            cuisine_type=cuisine_type,
        )

    def reassign_brand_hub(self, brand_id: str, new_hub_id: str) -> VirtualBrand:
        return self.service.reassign_brand_hub(brand_id, new_hub_id)

    def deactivate_brand(self, brand_id: str) -> VirtualBrand:
        return self.service.deactivate_brand(brand_id)

    def activate_brand(self, brand_id: str) -> VirtualBrand:
        return self.service.activate_brand(brand_id)

    def create_menu_item(self, dto: MenuItemDTO) -> MenuItem:
        station = (
            dto.station_type
            if isinstance(dto.station_type, StationType)
            else StationType(dto.station_type)
        )
        return self.service.create_menu_item(
            brand_id=dto.brand_id,
            item_name=dto.item_name,
            item_description=dto.item_description,
            station_type=station,
            item_base_price=dto.item_base_price,
        )

    def get_menu_item(self, item_id: str) -> MenuItem:
        return self.service.get_menu_item(item_id)

    def list_menu_items(
        self,
        brand_id: str | None = None,
        state: MenuItemState | str | None = None,
        station_type: StationType | str | None = None,
        include_archived: bool = False,
    ) -> list[MenuItem]:
        parsed_state = (
            MenuItemState(state) if isinstance(state, str) and state else state
        )
        parsed_station = (
            StationType(station_type)
            if isinstance(station_type, str) and station_type
            else station_type
        )
        return self.service.list_menu_items(
            brand_id=brand_id,
            state=parsed_state,
            station_type=parsed_station,
            include_archived=include_archived,
        )

    def update_menu_item(
        self,
        item_id: str,
        item_name: str | None = None,
        item_description: str | None = None,
        station_type: StationType | str | None = None,
        item_base_price: Decimal | int | str | None = None,
    ) -> MenuItem:
        parsed_station = (
            StationType(station_type)
            if isinstance(station_type, str) and station_type
            else station_type
        )
        return self.service.update_menu_item(
            item_id=item_id,
            item_name=item_name,
            item_description=item_description,
            station_type=parsed_station,
            item_base_price=item_base_price,
        )

    def toggle_item_availability(self, item_id: str, is_out_of_stock: bool) -> MenuItem:
        return self.service.toggle_item_availability(item_id, is_out_of_stock=is_out_of_stock)

    def deactivate_menu_item(self, item_id: str) -> MenuItem:
        return self.service.deactivate_menu_item(item_id)

    def activate_menu_item(self, item_id: str) -> MenuItem:
        return self.service.activate_menu_item(item_id)
