"""In-memory virtual brand repository for UC #14 (author: 524H0006)."""
from __future__ import annotations

from dataclasses import dataclass, field

from ...domain.entities.virtual_brand import VirtualBrand


@dataclass
class InMemoryVirtualBrandRepository:
    brands: dict[str, VirtualBrand] = field(default_factory=dict)

    def find_by_id(self, brand_id: str) -> VirtualBrand | None:
        return self.brands.get(brand_id)

    def list_all(self, include_archived: bool = False) -> list[VirtualBrand]:
        if include_archived:
            return list(self.brands.values())
        return [b for b in self.brands.values() if not b.is_archived]

    def list_by_hub_id(self, hub_id: str, include_archived: bool = False) -> list[VirtualBrand]:
        return [b for b in self.list_all(include_archived)
                if b.assigned_hub_id == hub_id]

    def save(self, brand: VirtualBrand) -> None:
        self.brands[brand.brand_id] = brand
