"""In-memory hub repository for UC #3 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass, field

from ...domain.entities.hub import Hub


@dataclass
class InMemoryHubRepository:
    hubs: dict[str, Hub] = field(default_factory=dict)

    def find_by_id(self, hub_id: str) -> Hub | None:
        return self.hubs.get(hub_id)

    def save(self, hub: Hub) -> None:
        self.hubs[hub.hub_id] = hub
