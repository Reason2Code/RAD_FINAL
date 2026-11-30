"""In-memory menu item repository for UC #14 (author: 524H0006)."""
from __future__ import annotations

from dataclasses import dataclass, field
from ...domain.entities.menu_item import MenuItem
from ...domain.entities.catalog_enums import MenuItemState, StationType

@dataclass
class InMemoryMenuItemRepository:
    items: dict[str, MenuItem] = field(default_factory=dict)

    def save(self, item: MenuItem):
        self.items[item.item_id] = item

    def find_by_id(self, item_id: str) -> MenuItem | None:
        return self.items.get(item_id)

    def list_all(self, include_archived: bool = False) -> list[MenuItem]:
        if include_archived:
            return list(self.items.values())
        return [i for i in self.items.values() if not i.is_archived]

    def filter(
        self,
        brand_id: str | None = None,
        state: MenuItemState | None = None,
        station_type: StationType | None = None,
        include_archived: bool = False,
    ) -> list[MenuItem]:
        source = self.list_all(include_archived=(include_archived or state == MenuItemState.ARCHIVED))
        return [
            item
            for item in source
            if (brand_id is None or item.brand_id == brand_id)
            and (state is None or item.item_state == state)
            and (station_type is None or item.station_type == station_type)
        ]