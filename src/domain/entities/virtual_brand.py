"""Virtual brand entity for UC #14 (author: 524H0006)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4


@dataclass
class VirtualBrand:
    brand_name: str
    assigned_hub_id: str
    cuisine_type: str
    is_archived: bool = False
    brand_id: str = field(default_factory=lambda: str(uuid4()))
    brand_description: str | None = None
    archived_at: datetime | None = None
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        self.brand_name = self.brand_name.strip()
        self.cuisine_type = self.cuisine_type.strip()
        if not self.brand_name:
            raise ValueError("Brand name cannot be empty.")
        if not self.cuisine_type:
            raise ValueError("Cuisine type cannot be empty.")

    def update_details(
        self,
        brand_name: str | None = None,
        brand_description: str | None = None,
        cuisine_type: str | None = None,
    ) -> None:
        if self.is_archived:
            raise ValueError("Cannot update an archived brand.")
        if brand_name is not None:
            if not brand_name.strip():
                raise ValueError("Brand name cannot be empty.")
            self.brand_name = brand_name.strip()
        if brand_description is not None:
            if not brand_description.strip():
                raise ValueError("Brand description cannot be empty.")
            self.brand_description = brand_description.strip()
        if cuisine_type is not None:
            if not cuisine_type.strip():
                raise ValueError("Cuisine type cannot be empty.")
            self.cuisine_type = cuisine_type.strip()
        self.updated_at = datetime.now(timezone.utc)

    def assign_to_hub(self, hub_id: str) -> None:
        if self.is_archived:
            raise ValueError("Cannot assign hub to an archived brand.")
        if not hub_id.strip():
            raise ValueError("Hub ID cannot be empty.")
        self.assigned_hub_id = hub_id.strip()
        self.updated_at = datetime.now(timezone.utc)

    def deactivate(self) -> None:
        self.is_archived = True
        self.archived_at = datetime.now(timezone.utc)
        self.updated_at = datetime.now(timezone.utc)

    def activate(self) -> None:
        self.is_archived = False
        self.archived_at = None
        self.updated_at = datetime.now(timezone.utc)
