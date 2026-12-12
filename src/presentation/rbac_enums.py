"""RBAC enumerations for SaigonBite presentation layer."""
from __future__ import annotations

from enum import Enum


class UserRole(str, Enum):
    """Supported application roles in the presentation layer."""

    CUSTOMER = "CUSTOMER"
    HUB_STAFF = "HUB_STAFF"
    SHIPPER = "SHIPPER"
    ADMINISTRATOR = "ADMINISTRATOR"

    @property
    def label(self) -> str:
        labels = {
            UserRole.CUSTOMER: "Customer",
            UserRole.HUB_STAFF: "Hub Staff",
            UserRole.SHIPPER: "Shipper",
            UserRole.ADMINISTRATOR: "Administrator",
        }
        return labels[self]

    @property
    def badge_color(self) -> str:
        colors = {
            UserRole.CUSTOMER: "primary",
            UserRole.HUB_STAFF: "deep-orange",
            UserRole.SHIPPER: "teal",
            UserRole.ADMINISTRATOR: "purple",
        }
        return colors[self]

    @property
    def description(self) -> str:
        descriptions = {
            UserRole.CUSTOMER: "Browse menus, manage addresses, place and track food orders",
            UserRole.HUB_STAFF: "Operate Hub Kitchen KDS and manage virtual brand menus",
            UserRole.SHIPPER: "Accept proximity dispatches, scan rack QR, and reconcile COD",
            UserRole.ADMINISTRATOR: "Oversee platform catalogs, operational views, and financial reports",
        }
        return descriptions[self]


class AccessDecision(str, Enum):
    """Authorization outcomes when evaluating a route request."""

    ALLOW = "ALLOW"
    REDIRECT_LOGIN = "REDIRECT_LOGIN"
    REDIRECT_HOME = "REDIRECT_HOME"
    DENY = "DENY"
