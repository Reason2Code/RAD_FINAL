"""Staff account credential value object for presentation-layer RBAC sign-in."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from .rbac_enums import UserRole


@dataclass(frozen=True)
class StaffCredential:
    """Seeded credential record for Hub Staff, Shipper, and Administrator roles."""

    user_id: str
    full_name: str
    role: UserRole
    identifier: str
    password: str
    hub_id: Optional[str] = None
    shipper_id: Optional[str] = None
