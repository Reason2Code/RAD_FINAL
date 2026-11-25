"""In-memory menu repository for UC #3 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class InMemoryMenuRepository:
    item_to_hub: dict[str, str] = field(default_factory=dict)
    item_availability: dict[str, bool] = field(default_factory=dict)

    def hub_id_for(self, menu_item_id: str) -> str:
        return self.item_to_hub[menu_item_id]

    def set_availability(self, menu_item_id: str, available: bool) -> None:
        self.item_availability[menu_item_id] = available

    def is_available(self, menu_item_id: str) -> bool:
        return self.item_availability.get(menu_item_id, True)
