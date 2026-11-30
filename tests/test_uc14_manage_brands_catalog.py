"""Tests for UC #14: Manage Brands & Menu Catalog (author: 524H0006)."""
from __future__ import annotations

from decimal import Decimal

import pytest

from src.controllers.brand_dto import BrandDTO
from src.controllers.menu_catalog_controller import MenuCatalogController
from src.controllers.menu_item_dto import MenuItemDTO
from src.data_access.repositories.hub_repository import InMemoryHubRepository
from src.data_access.repositories.menu_item_repository import InMemoryMenuItemRepository
from src.data_access.repositories.menu_repository import InMemoryMenuRepository
from src.data_access.repositories.virtual_brand_repository import InMemoryVirtualBrandRepository
from src.domain.entities.catalog_enums import MenuItemState, StationType
from src.domain.entities.hub import Hub
from src.domain.entities.menu_item import MenuItem
from src.domain.entities.virtual_brand import VirtualBrand
from src.domain.services.catalog_service import CatalogService


@pytest.fixture
def hubs():
    repo = InMemoryHubRepository()
    repo.save(Hub("HUB-001", "District 1 Central Hub", "District 1", 10.7769, 106.7009, 30, 5))
    repo.save(Hub("HUB-002", "District 7 South Hub", "District 7", 10.7340, 106.7218, 25, 2))
    return repo


@pytest.fixture
def legacy_menu_repo():
    return InMemoryMenuRepository()


@pytest.fixture
def service(hubs, legacy_menu_repo):
    return CatalogService(
        brand_repository=InMemoryVirtualBrandRepository(),
        menu_item_repository=InMemoryMenuItemRepository(),
        hub_repository=hubs,
        legacy_menu_repository=legacy_menu_repo,
    )


@pytest.fixture
def controller(service):
    return MenuCatalogController(service)


def test_create_virtual_brand_persists_under_hub(controller):
    brand = controller.create_brand(
        BrandDTO(
            brand_name="Phở Chợ Lớn",
            hub_id="HUB-001",
            cuisine_type="Traditional Vietnamese Pho",
            brand_description="Slow-simmered beef broth bowls",
        )
    )
    assert brand.brand_name == "Phở Chợ Lớn"
    assert brand.assigned_hub_id == "HUB-001"
    assert brand.is_archived is False
    assert controller.get_brand(brand.brand_id).brand_id == brand.brand_id


def test_create_brand_rejects_empty_name_or_cuisine(controller):
    with pytest.raises(ValueError, match="Brand name cannot be empty"):
        controller.create_brand(BrandDTO(brand_name="   ", hub_id="HUB-001", cuisine_type="Pho"))

    with pytest.raises(ValueError, match="Cuisine type cannot be empty"):
        controller.create_brand(BrandDTO(brand_name="Bếp Cô Ba", hub_id="HUB-001", cuisine_type=" "))


def test_create_brand_rejects_unknown_hub(controller):
    with pytest.raises(ValueError, match="Hub 'HUB-999' not found"):
        controller.create_brand(
            BrandDTO(brand_name="Ghost Kitchen", hub_id="HUB-999", cuisine_type="Fusion")
        )


def test_duplicate_active_brand_name_in_same_hub_rejected(controller):
    controller.create_brand(
        BrandDTO(brand_name="Saigon Pho House", hub_id="HUB-001", cuisine_type="Noodles")
    )
    with pytest.raises(ValueError, match="already exists in hub"):
        controller.create_brand(
            BrandDTO(brand_name="saigon pho house", hub_id="HUB-001", cuisine_type="Noodles")
        )


def test_same_brand_name_allowed_in_different_hubs(controller):
    b1 = controller.create_brand(
        BrandDTO(brand_name="Bánh Mì Giòn", hub_id="HUB-001", cuisine_type="Street Food")
    )
    b2 = controller.create_brand(
        BrandDTO(brand_name="Bánh Mì Giòn", hub_id="HUB-002", cuisine_type="Street Food")
    )
    assert b1.brand_id != b2.brand_id
    assert len(controller.list_brands(hub_id="HUB-001")) == 1
    assert len(controller.list_brands(hub_id="HUB-002")) == 1


def test_list_brands_filters_by_hub_and_archive_flag(controller):
    b1 = controller.create_brand(
        BrandDTO(brand_name="Brand D1", hub_id="HUB-001", cuisine_type="Pho")
    )
    b2 = controller.create_brand(
        BrandDTO(brand_name="Brand D7", hub_id="HUB-002", cuisine_type="Rice")
    )
    controller.deactivate_brand(b2.brand_id)

    assert [b.brand_id for b in controller.list_brands()] == [b1.brand_id]
    assert len(controller.list_brands(include_archived=True)) == 2
    assert controller.list_brands(hub_id="HUB-002") == []
    assert [b.brand_id for b in controller.list_brands(hub_id="HUB-002", include_archived=True)] == [
        b2.brand_id
    ]


def test_update_brand_details_and_duplicate_name_guard(controller):
    b1 = controller.create_brand(
        BrandDTO(brand_name="Pho One", hub_id="HUB-001", cuisine_type="Noodles")
    )
    b2 = controller.create_brand(
        BrandDTO(brand_name="Banh Mi Two", hub_id="HUB-001", cuisine_type="Street Food")
    )

    updated = controller.update_brand(
        b1.brand_id,
        brand_name="Pho Signature",
        brand_description="Updated heritage recipe",
        cuisine_type="Northern Pho",
    )
    assert updated.brand_name == "Pho Signature"
    assert updated.brand_description == "Updated heritage recipe"
    assert updated.cuisine_type == "Northern Pho"

    with pytest.raises(ValueError, match="already exists in hub"):
        controller.update_brand(b2.brand_id, brand_name="pho signature")


def test_reassign_brand_hub_syncs_legacy_menu_mapping(controller, legacy_menu_repo):
    brand = controller.create_brand(
        BrandDTO(brand_name="Cơm Tấm Đêm", hub_id="HUB-001", cuisine_type="Rice")
    )
    item = controller.create_menu_item(
        MenuItemDTO(
            item_name="Cơm Tấm Sườn",
            brand_id=brand.brand_id,
            station_type=StationType.GRILL,
            item_base_price=Decimal("65000"),
            item_description="Grilled pork chop over broken rice",
        )
    )
    assert legacy_menu_repo.hub_id_for(item.item_id) == "HUB-001"

    reassigned = controller.reassign_brand_hub(brand.brand_id, "HUB-002")
    assert reassigned.assigned_hub_id == "HUB-002"
    assert legacy_menu_repo.hub_id_for(item.item_id) == "HUB-002"


def test_deactivate_brand_cascades_to_active_menu_items(controller):
    brand = controller.create_brand(
        BrandDTO(brand_name="Trà Sữa Bếp Mẹ", hub_id="HUB-001", cuisine_type="Beverages")
    )
    item = controller.create_menu_item(
        MenuItemDTO(
            item_name="Trà Sữa Trân Châu",
            brand_id=brand.brand_id,
            station_type=StationType.ASSEMBLY,
            item_base_price=Decimal("39000"),
        )
    )

    archived_brand = controller.deactivate_brand(brand.brand_id)
    assert archived_brand.is_archived is True
    assert archived_brand.archived_at is not None

    refreshed_item = controller.get_menu_item(item.item_id)
    assert refreshed_item.is_archived is True
    assert refreshed_item.is_available is False
    assert refreshed_item.item_state == MenuItemState.ARCHIVED


def test_activate_brand_restores_brand_to_active(controller):
    brand = controller.create_brand(
        BrandDTO(brand_name="Bún Bò Cố Đô", hub_id="HUB-001", cuisine_type="Central Noodles")
    )
    controller.deactivate_brand(brand.brand_id)
    restored = controller.activate_brand(brand.brand_id)
    assert restored.is_archived is False
    assert restored.archived_at is None


def test_cannot_update_or_reassign_archived_brand(controller):
    brand = controller.create_brand(
        BrandDTO(brand_name="Retired Brand", hub_id="HUB-001", cuisine_type="Snacks")
    )
    controller.deactivate_brand(brand.brand_id)

    with pytest.raises(ValueError, match="archived brand"):
        controller.update_brand(brand.brand_id, brand_name="New Name")

    with pytest.raises(ValueError, match="archived brand"):
        controller.reassign_brand_hub(brand.brand_id, "HUB-002")


def test_create_menu_item_persists_and_maps_to_brand_hub(controller, legacy_menu_repo):
    brand = controller.create_brand(
        BrandDTO(brand_name="Phở Chợ Lớn", hub_id="HUB-001", cuisine_type="Pho")
    )
    item = controller.create_menu_item(
        MenuItemDTO(
            item_name="Phở Bò Đặc Biệt",
            brand_id=brand.brand_id,
            station_type="BROTH",
            item_base_price="75000",
            item_description="Brisket, rare steak, and tendon",
        )
    )
    assert item.item_state == MenuItemState.AVAILABLE
    assert item.is_available is True
    assert item.station_type == StationType.BROTH
    assert item.item_base_price == Decimal("75000.00")
    assert legacy_menu_repo.hub_id_for(item.item_id) == "HUB-001"


def test_create_menu_item_rejects_non_positive_price_or_empty_name(controller):
    brand = controller.create_brand(
        BrandDTO(brand_name="Phở Chợ Lớn", hub_id="HUB-001", cuisine_type="Pho")
    )
    with pytest.raises(ValueError, match="greater than 0"):
        controller.create_menu_item(
            MenuItemDTO(
                item_name="Free Dish",
                brand_id=brand.brand_id,
                station_type=StationType.BROTH,
                item_base_price=0,
            )
        )

    with pytest.raises(ValueError, match="Item name cannot be empty"):
        controller.create_menu_item(
            MenuItemDTO(
                item_name="   ",
                brand_id=brand.brand_id,
                station_type=StationType.BROTH,
                item_base_price=50000,
            )
        )


def test_create_menu_item_rejects_archived_brand(controller):
    brand = controller.create_brand(
        BrandDTO(brand_name="Archived Brand", hub_id="HUB-001", cuisine_type="Pho")
    )
    controller.deactivate_brand(brand.brand_id)

    with pytest.raises(ValueError, match="is archived"):
        controller.create_menu_item(
            MenuItemDTO(
                item_name="Phở Gà",
                brand_id=brand.brand_id,
                station_type=StationType.BROTH,
                item_base_price=60000,
            )
        )


def test_duplicate_active_item_name_in_same_brand_rejected(controller):
    brand = controller.create_brand(
        BrandDTO(brand_name="Bánh Mì Saigon", hub_id="HUB-001", cuisine_type="Street Food")
    )
    controller.create_menu_item(
        MenuItemDTO(
            item_name="Bánh Mì Thịt Nướng",
            brand_id=brand.brand_id,
            station_type=StationType.GRILL,
            item_base_price=45000,
        )
    )
    with pytest.raises(ValueError, match="already exists in this brand"):
        controller.create_menu_item(
            MenuItemDTO(
                item_name="bánh mì thịt nướng",
                brand_id=brand.brand_id,
                station_type=StationType.GRILL,
                item_base_price=48000,
            )
        )


def test_list_menu_items_filters_by_brand_state_and_station(controller):
    brand = controller.create_brand(
        BrandDTO(brand_name="Multi Station Brand", hub_id="HUB-001", cuisine_type="Vietnamese")
    )
    i1 = controller.create_menu_item(
        MenuItemDTO("Phở Bò", brand.brand_id, StationType.BROTH, 75000, "Beef pho")
    )
    i2 = controller.create_menu_item(
        MenuItemDTO("Thịt Nướng", brand.brand_id, StationType.GRILL, 55000, "Grilled pork")
    )
    i3 = controller.create_menu_item(
        MenuItemDTO("Gỏi Cuốn", brand.brand_id, StationType.ASSEMBLY, 40000, "Spring rolls")
    )
    controller.toggle_item_availability(i2.item_id, is_out_of_stock=True)
    controller.deactivate_menu_item(i3.item_id)

    broth_items = controller.list_menu_items(brand_id=brand.brand_id, station_type="BROTH")
    assert [i.item_id for i in broth_items] == [i1.item_id]

    stockout_items = controller.list_menu_items(brand_id=brand.brand_id, state="OUT_OF_STOCK")
    assert [i.item_id for i in stockout_items] == [i2.item_id]

    archived_items = controller.list_menu_items(brand_id=brand.brand_id, state="ARCHIVED")
    assert [i.item_id for i in archived_items] == [i3.item_id]


def test_update_menu_item_price_station_and_description(controller):
    brand = controller.create_brand(
        BrandDTO(brand_name="Phở Chợ Lớn", hub_id="HUB-001", cuisine_type="Pho")
    )
    item = controller.create_menu_item(
        MenuItemDTO("Phở Tái", brand.brand_id, StationType.BROTH, 65000, "Rare beef")
    )
    updated = controller.update_menu_item(
        item.item_id,
        item_name="Phở Tái Nạm",
        item_description="Rare beef and flank",
        station_type="ASSEMBLY",
        item_base_price=72000,
    )
    assert updated.item_name == "Phở Tái Nạm"
    assert updated.item_description == "Rare beef and flank"
    assert updated.station_type == StationType.ASSEMBLY
    assert updated.item_base_price == Decimal("72000.00")


def test_toggle_item_availability_out_of_stock_and_restock(controller):
    brand = controller.create_brand(
        BrandDTO(brand_name="Phở Chợ Lớn", hub_id="HUB-001", cuisine_type="Pho")
    )
    item = controller.create_menu_item(
        MenuItemDTO("Phở Gà Ta", brand.brand_id, StationType.BROTH, 68000, "Chicken pho")
    )

    stocked_out = controller.toggle_item_availability(item.item_id, is_out_of_stock=True)
    assert stocked_out.item_state == MenuItemState.OUT_OF_STOCK
    assert stocked_out.is_available is False

    restocked = controller.toggle_item_availability(item.item_id, is_out_of_stock=False)
    assert restocked.item_state == MenuItemState.AVAILABLE
    assert restocked.is_available is True


def test_cannot_toggle_availability_on_archived_item(controller):
    brand = controller.create_brand(
        BrandDTO(brand_name="Phở Chợ Lớn", hub_id="HUB-001", cuisine_type="Pho")
    )
    item = controller.create_menu_item(
        MenuItemDTO("Old Dish", brand.brand_id, StationType.BROTH, 50000, "Discontinued")
    )
    controller.deactivate_menu_item(item.item_id)

    with pytest.raises(ValueError, match="archived menu item"):
        controller.toggle_item_availability(item.item_id, is_out_of_stock=False)


def test_deactivate_and_activate_menu_item_soft_delete(controller):
    brand = controller.create_brand(
        BrandDTO(brand_name="Phở Chợ Lớn", hub_id="HUB-001", cuisine_type="Pho")
    )
    item = controller.create_menu_item(
        MenuItemDTO("Seasonal Soup", brand.brand_id, StationType.BROTH, 60000, "Limited")
    )

    archived = controller.deactivate_menu_item(item.item_id)
    assert archived.is_archived is True
    assert archived.item_state == MenuItemState.ARCHIVED
    assert controller.list_menu_items(brand_id=brand.brand_id) == []

    restored = controller.activate_menu_item(item.item_id)
    assert restored.is_archived is False
    assert restored.is_available is True
    assert restored.item_state == MenuItemState.AVAILABLE


def test_archived_brand_name_can_be_reused_by_new_brand(controller):
    first = controller.create_brand(
        BrandDTO(brand_name="Saigon Grill", hub_id="HUB-001", cuisine_type="BBQ")
    )
    controller.deactivate_brand(first.brand_id)

    replacement = controller.create_brand(
        BrandDTO(brand_name="Saigon Grill", hub_id="HUB-001", cuisine_type="BBQ")
    )
    assert replacement.brand_id != first.brand_id
    assert replacement.is_archived is False


def test_catalog_entity_direct_validation_guards():
    with pytest.raises(ValueError, match="Brand name cannot be empty"):
        VirtualBrand(brand_name="  ", assigned_hub_id="HUB-001", cuisine_type="Pho")

    with pytest.raises(ValueError, match="greater than 0"):
        MenuItem(
            item_name="Bad Price",
            item_description="Invalid",
            brand_id="BR-001",
            station_type=StationType.GRILL,
            item_base_price=Decimal("-1000"),
        )
