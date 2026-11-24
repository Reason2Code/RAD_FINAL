"""In-memory menu repository for UC #3 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class InMemoryMenuRepository:
    item_to_hub: dict[str, str] = field(default_factory=dict)

    def hub_id_for(self, menu_item_id: str) -> str:
        return self.item_to_hub[menu_item_id]
