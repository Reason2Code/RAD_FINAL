"""Navigation item specification for RBAC-filtered menus."""
from __future__ import annotations

from dataclasses import dataclass
from typing import FrozenSet

from .rbac_enums import UserRole


@dataclass(frozen=True)
class NavItemSpec:
    """Declarative navigation link bound to RBAC visibility rules."""

    label: str
    route: str
    allowed_roles: FrozenSet[UserRole]
    allow_guest: bool = False
