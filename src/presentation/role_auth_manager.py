"""Multi-role authentication manager for SaigonBite presentation layer."""
from __future__ import annotations

from typing import Optional

from ..controllers.customer_controller import CustomerAccountController
from ..domain.entities.customer_account import CustomerAccount
from .rbac_enums import UserRole
from .staff_credential import StaffCredential
from .user_session import UserSession


class RoleAuthManager:
    """Authenticates Customer, Hub Staff, Shipper, and Administrator sessions."""

    def __init__(
        self,
        customer_controller: CustomerAccountController,
        staff_accounts: Optional[list[StaffCredential]] = None,
    ) -> None:
        self._customer_controller = customer_controller
        accounts = staff_accounts if staff_accounts is not None else self._default_staff_accounts()
        self._staff_by_role: dict[UserRole, list[StaffCredential]] = {
            UserRole.HUB_STAFF: [],
            UserRole.SHIPPER: [],
            UserRole.ADMINISTRATOR: [],
        }
        for account in accounts:
            self._staff_by_role.setdefault(account.role, []).append(account)

    @staticmethod
    def _default_staff_accounts() -> list[StaffCredential]:
        return [
            StaffCredential(
                user_id="HST-001",
                full_name="Tran Thi Bich (Hub D1 Staff)",
                role=UserRole.HUB_STAFF,
                identifier="hubstaff@saigonbite.vn",
                password="hubstaff123",
                hub_id="HUB-001",
            ),
            StaffCredential(
                user_id="SHP-001",
                full_name="Le Minh Tuan",
                role=UserRole.SHIPPER,
                identifier="0909888777",
                password="shipper123",
                shipper_id="SHP-001",
            ),
            StaffCredential(
                user_id="SHP-001",
                full_name="Le Minh Tuan",
                role=UserRole.SHIPPER,
                identifier="shipper@saigonbite.vn",
                password="shipper123",
                shipper_id="SHP-001",
            ),
            StaffCredential(
                user_id="ADM-001",
                full_name="Pham Khanh Dang (Platform Admin)",
                role=UserRole.ADMINISTRATOR,
                identifier="admin@saigonbite.vn",
                password="admin123",
            ),
        ]

    def authenticate(self, role: UserRole, identifier: str, password: str) -> UserSession:
        """Authenticate credentials against the selected role and build a UserSession."""
        clean_id = (identifier or "").strip()
        clean_pwd = password or ""
        if not clean_id or not clean_pwd:
            raise ValueError("Identifier and password are required.")

        if role is UserRole.CUSTOMER:
            customer = self._customer_controller.login(clean_id, clean_pwd)
            return self.session_from_customer(customer)

        candidates = self._staff_by_role.get(role, [])
        for cred in candidates:
            if cred.identifier.lower() == clean_id.lower() and cred.password == clean_pwd:
                return UserSession(
                    user_id=cred.user_id,
                    full_name=cred.full_name,
                    role=cred.role,
                    contact=cred.identifier,
                    hub_id=cred.hub_id,
                    shipper_id=cred.shipper_id,
                )

        raise ValueError(f"Invalid {role.label} credentials.")

    def session_from_customer(self, customer: CustomerAccount) -> UserSession:
        """Wrap an authenticated or newly verified CustomerAccount in a UserSession."""
        return UserSession(
            user_id=customer.customer_id,
            full_name=customer.full_name,
            role=UserRole.CUSTOMER,
            contact=customer.contact_identifier(),
            customer=customer,
        )

    def demo_credentials(self) -> dict[UserRole, tuple[str, str, str]]:
        """Return (identifier, password, button_caption) for quick demo sign-in."""
        return {
            UserRole.CUSTOMER: ("0901234567", "demo123", "Customer — Nguyen Van A"),
            UserRole.HUB_STAFF: ("hubstaff@saigonbite.vn", "hubstaff123", "Hub Staff — Hub D1 & Brands"),
            UserRole.SHIPPER: ("0909888777", "shipper123", "Shipper — Le Minh Tuan (SHP-001)"),
            UserRole.ADMINISTRATOR: ("admin@saigonbite.vn", "admin123", "Administrator — Platform Admin"),
        }
