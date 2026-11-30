"""Virtual brand data transfer object for UC #14 (author: 524H0006)."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class BrandDTO:
    brand_name: str
    hub_id: str
    cuisine_type: str
    brand_description: str | None = None
    brand_id: str | None = None