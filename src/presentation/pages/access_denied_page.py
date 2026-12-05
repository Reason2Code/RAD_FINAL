"""403 Access Denied page for SaigonBite presentation RBAC."""
from __future__ import annotations

from typing import Optional, Sequence

from nicegui import ui

from ..components.base_page import BasePage
from ..components.layout import Layout
from ..components.ui_components import Card
from ..rbac_enums import UserRole
from ..user_session import UserSession


class AccessDeniedPage(BasePage):
    """Displays an explicit 403 RBAC restriction screen when a role lacks permission."""

    def __init__(
        self,
        layout: Layout,
        attempted_route: str,
        session: Optional[UserSession],
        required_roles: Sequence[UserRole],
        fallback_route: str = "/",
        reason: Optional[str] = None,
    ) -> None:
        super().__init__(layout)
        self._attempted_route = attempted_route
        self._session = session
        self._required_roles = tuple(required_roles)
        self._fallback_route = fallback_route
        self._reason = reason

    def build(self) -> None:
        role_label = self._session.role.label if self._session else "Guest"
        required_text = (
            ", ".join(r.label for r in self._required_roles)
            if self._required_roles
            else "Authorized Role"
        )
        detail_msg = (
            self._reason
            or f"Your current role ({role_label}) does not have permission to access {self._attempted_route}."
        )

        with ui.column().classes("w-full max-w-xl mx-auto py-8 gap-6"):
            with Card("", "", classes="w-full p-8 border border-red-200 shadow-sm"):
                with ui.column().classes("w-full items-center text-center gap-3"):
                    ui.icon("gpp_bad").classes("text-6xl text-red-600")
                    ui.label("403 — Access Denied").classes("text-h4 font-bold text-slate-900")
                    ui.label(detail_msg).classes("text-body1 text-slate-600")

                ui.separator().classes("my-2")

                with ui.column().classes("w-full gap-2 bg-slate-50 rounded-lg p-4"):
                    with ui.row().classes("w-full justify-between items-center"):
                        ui.label("Requested Route").classes("text-sm text-slate-500")
                        ui.label(self._attempted_route).classes("text-sm font-mono font-semibold")
                    with ui.row().classes("w-full justify-between items-center"):
                        ui.label("Signed-In Role").classes("text-sm text-slate-500")
                        badge_color = self._session.role.badge_color if self._session else "grey"
                        ui.badge(role_label, color=badge_color).classes("px-2 py-0.5")
                    with ui.row().classes("w-full justify-between items-center"):
                        ui.label("Permitted Role(s)").classes("text-sm text-slate-500")
                        ui.label(required_text).classes("text-sm font-semibold text-slate-800")

                with ui.row().classes("w-full justify-center gap-3 mt-4"):
                    ui.button(
                        "Go to My Workspace",
                        icon="dashboard",
                        on_click=lambda: ui.navigate.to(self._fallback_route),
                    ).classes("bg-primary text-white")
                    ui.button(
                        "Switch Role / Sign In",
                        icon="swap_horiz",
                        on_click=lambda: ui.navigate.to("/login"),
                    ).props("outline")
