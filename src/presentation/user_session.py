"""Authenticated user session model for SaigonBite presentation RBAC."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from ..domain.entities.customer_account import CustomerAccount
from .rbac_enums import UserRole


@dataclass
class UserSession:
    """Represents the active user identity and role in the presentation layer."""

    user_id: str
    full_name: str
    role: UserRole
    contact: str = ""
    customer: Optional[CustomerAccount] = None
    hub_id: Optional[str] = None
    shipper_id: Optional[str] = None

    def has_role(self, *roles: UserRole) -> bool:
        """Return True when the session matches any of the supplied roles."""
        return self.role in roles

    def to_user_info(self) -> dict[str, str]:
        """Serialize display metadata for the shared header component."""
        return {
            "id": self.user_id,
            "name": self.full_name,
            "role": self.role.label,
            "role_value": self.role.value,
            "badge_color": self.role.badge_color,
        }
