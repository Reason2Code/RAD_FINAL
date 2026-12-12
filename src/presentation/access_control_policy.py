"""Role-Based Access Control (RBAC) policy engine for SaigonBite presentation."""
from __future__ import annotations

from typing import FrozenSet, Optional

from .nav_item_spec import NavItemSpec
from .rbac_enums import AccessDecision, UserRole
from .user_session import UserSession


class AccessControlPolicy:
    """Evaluates route authorization, order visibility, and navigation items per role."""

    ALL_ROLES: FrozenSet[UserRole] = frozenset(UserRole)
    ROLE_DISPLAY_ORDER: tuple[UserRole, ...] = (
        UserRole.CUSTOMER,
        UserRole.HUB_STAFF,
        UserRole.SHIPPER,
        UserRole.ADMINISTRATOR,
    )

    def __init__(self) -> None:
        self._public_routes: FrozenSet[str] = frozenset({"/", "/login"})
        self._guest_only_routes: FrozenSet[str] = frozenset({"/register"})
        self._guest_browsable_routes: FrozenSet[str] = frozenset({"/menu"})

        self._route_permissions: dict[str, FrozenSet[UserRole]] = {
            "/": self.ALL_ROLES,
            "/login": self.ALL_ROLES,
            "/profile": self.ALL_ROLES,
            "/track/{order_id}": self.ALL_ROLES,
            "/menu": frozenset({UserRole.CUSTOMER, UserRole.ADMINISTRATOR}),
            "/checkout": frozenset({UserRole.CUSTOMER}),
            "/addresses": frozenset({UserRole.CUSTOMER}),
            "/kitchen": frozenset({UserRole.HUB_STAFF, UserRole.ADMINISTRATOR}),
            "/shipper": frozenset({UserRole.SHIPPER, UserRole.ADMINISTRATOR}),
            "/catalog": frozenset({UserRole.HUB_STAFF, UserRole.ADMINISTRATOR}),
            "/catalog/{brand_id}": frozenset({UserRole.HUB_STAFF, UserRole.ADMINISTRATOR}),
            "/reports": frozenset({UserRole.ADMINISTRATOR}),
        }

        self._default_routes: dict[UserRole, str] = {
            UserRole.CUSTOMER: "/menu",
            UserRole.HUB_STAFF: "/kitchen",
            UserRole.SHIPPER: "/shipper",
            UserRole.ADMINISTRATOR: "/reports",
        }

        self._nav_catalog: tuple[NavItemSpec, ...] = (
            NavItemSpec("Home", "/", self.ALL_ROLES, allow_guest=True),
            NavItemSpec(
                "Menu",
                "/menu",
                frozenset({UserRole.CUSTOMER, UserRole.ADMINISTRATOR}),
                allow_guest=True,
            ),
            NavItemSpec("Checkout", "/checkout", frozenset({UserRole.CUSTOMER})),
            NavItemSpec("Addresses", "/addresses", frozenset({UserRole.CUSTOMER})),
            NavItemSpec(
                "Kitchen KDS",
                "/kitchen",
                frozenset({UserRole.HUB_STAFF, UserRole.ADMINISTRATOR}),
            ),
            NavItemSpec(
                "Shipper",
                "/shipper",
                frozenset({UserRole.SHIPPER, UserRole.ADMINISTRATOR}),
            ),
            NavItemSpec(
                "Catalog",
                "/catalog",
                frozenset({UserRole.HUB_STAFF, UserRole.ADMINISTRATOR}),
            ),
            NavItemSpec("Reports", "/reports", frozenset({UserRole.ADMINISTRATOR})),
        )

    def normalize_route(self, route: str) -> str:
        """Map concrete URL paths to canonical route patterns."""
        clean = (route or "/").split("?", 1)[0].strip()
        if not clean.startswith("/"):
            clean = f"/{clean}"
        if len(clean) > 1 and clean.endswith("/"):
            clean = clean.rstrip("/")

        if clean.startswith("/catalog/") and clean != "/catalog/{brand_id}":
            return "/catalog/{brand_id}"
        if clean.startswith("/track/") and clean != "/track/{order_id}":
            return "/track/{order_id}"
        return clean

    def evaluate(self, route: str, session: Optional[UserSession]) -> AccessDecision:
        """Evaluate access decision for a given route and user session."""
        canonical = self.normalize_route(route)

        if canonical in self._guest_only_routes:
            return AccessDecision.ALLOW if session is None else AccessDecision.REDIRECT_HOME

        if canonical in self._public_routes:
            return AccessDecision.ALLOW

        if session is None:
            if canonical in self._guest_browsable_routes:
                return AccessDecision.ALLOW
            return AccessDecision.REDIRECT_LOGIN

        allowed_roles = self._route_permissions.get(canonical, frozenset())
        if session.role in allowed_roles:
            return AccessDecision.ALLOW
        return AccessDecision.DENY

    def can_access(self, role: Optional[UserRole], route: str) -> bool:
        """Check whether a role (or None for guest) is permitted to open a route."""
        canonical = self.normalize_route(route)
        if canonical in self._guest_only_routes:
            return role is None
        if canonical in self._public_routes:
            return True
        if role is None:
            return canonical in self._guest_browsable_routes
        return role in self._route_permissions.get(canonical, frozenset())

    def required_roles_for(self, route: str) -> tuple[UserRole, ...]:
        """Return ordered tuple of roles allowed to access the route."""
        canonical = self.normalize_route(route)
        if canonical in self._guest_only_routes:
            return (UserRole.CUSTOMER,)
        allowed = self._route_permissions.get(canonical, frozenset())
        return tuple(r for r in self.ROLE_DISPLAY_ORDER if r in allowed)

    def allowed_routes_for(self, role: UserRole) -> list[str]:
        """Return user-facing primary routes accessible to a given role."""
        return [
            item.route
            for item in self._nav_catalog
            if role in item.allowed_roles
        ]

    def default_route_for(self, role: Optional[UserRole]) -> str:
        """Return the default landing route for a role (or '/' for guests)."""
        if role is None:
            return "/"
        return self._default_routes.get(role, "/")

    def resolve_post_login_route(
        self,
        session: UserSession,
        requested_route: Optional[str] = None,
        has_cart: bool = False,
    ) -> str:
        """Choose the safest destination after sign-in or registration."""
        if requested_route:
            canonical = self.normalize_route(requested_route)
            if (
                canonical not in {"/", "/login", "/register"}
                and self.evaluate(requested_route, session) is AccessDecision.ALLOW
            ):
                return requested_route

        if session.role is UserRole.CUSTOMER and has_cart:
            return "/checkout"

        return self.default_route_for(session.role)

    def can_view_order(self, session: Optional[UserSession], order_customer_id: str) -> bool:
        """Enforce order-level visibility: customers can only track their own orders."""
        if session is None:
            return False
        if session.role is UserRole.CUSTOMER:
            return session.user_id == order_customer_id
        return session.role in {
            UserRole.HUB_STAFF,
            UserRole.SHIPPER,
            UserRole.ADMINISTRATOR,
        }

    def nav_items_for(self, session: Optional[UserSession]) -> list[NavItemSpec]:
        """Return navigation items visible for the current session."""
        if session is None:
            return [item for item in self._nav_catalog if item.allow_guest]
        return [item for item in self._nav_catalog if session.role in item.allowed_roles]
