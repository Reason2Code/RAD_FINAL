"""Multi-role RBAC login page for SaigonBite presentation (authors: 524H0003, 524H0023, 524H0006)."""
from __future__ import annotations

from typing import Callable, Optional, Union

from nicegui import ui

from ...controllers.customer_controller import CustomerAccountController
from ..components.base_page import BasePage
from ..components.layout import Layout
from ..components.ui_components import Card
from ..rbac_enums import UserRole
from ..role_auth_manager import RoleAuthManager
from ..user_session import UserSession


class LoginPage(BasePage):
    """Sign-in page supporting all 4 RBAC roles and 1-click demo authentication."""

    def __init__(
        self,
        layout: Layout,
        auth_manager: Union[RoleAuthManager, CustomerAccountController],
        on_login: Optional[Callable[[UserSession], None]] = None,
        initial_role: UserRole = UserRole.CUSTOMER,
    ):
        super().__init__(layout)
        self.auth_manager = (
            auth_manager
            if isinstance(auth_manager, RoleAuthManager)
            else RoleAuthManager(auth_manager)
        )
        self.on_login = on_login
        self._selected_role: UserRole = initial_role
        self._role_desc_label = None
        self._contact_in = None
        self._pwd_in = None
        self._register_btn = None
        self._demo_hint_label = None

    def build(self) -> None:
        demos = self.auth_manager.demo_credentials()
        default_id, default_pwd, _ = demos[self._selected_role]

        with ui.column().classes("w-full max-w-lg mx-auto gap-6"):
            with Card(
                "Sign In to SaigonBite",
                "Select your role to access authorized workspaces",
            ):
                role_options = {role.value: role.label for role in UserRole}
                role_select = ui.select(
                    options=role_options,
                    value=self._selected_role.value,
                    label="Account Role",
                    on_change=lambda e: self._on_role_change(UserRole(e.value)),
                ).classes("w-full")
                role_select.props("outlined")

                self._role_desc_label = ui.label(self._selected_role.description).classes(
                    "text-xs text-slate-600 bg-slate-50 border border-slate-200 rounded px-3 py-2 w-full"
                )

                self._contact_in = ui.input(
                    "Phone / Email / Account ID",
                    value=default_id,
                ).classes("w-full")
                self._pwd_in = ui.input(
                    "Password",
                    value=default_pwd,
                    password=True,
                    password_toggle_button=True,
                ).classes("w-full")

                with ui.row().classes("w-full justify-between items-center mt-2"):
                    self._register_btn = ui.button(
                        "Create Customer Account",
                        on_click=lambda: ui.navigate.to("/register"),
                    ).props("flat no-caps")
                    self._register_btn.visible = self._selected_role is UserRole.CUSTOMER
                    ui.space()
                    ui.button(
                        "Sign In",
                        icon="login",
                        on_click=lambda: self._submit(
                            self._selected_role,
                            self._contact_in.value,
                            self._pwd_in.value,
                        ),
                    ).classes("bg-primary text-white px-6")

                self._demo_hint_label = ui.label(
                    self._hint_text_for(self._selected_role)
                ).classes("text-xs text-gray-500 mt-1")

            with Card(
                "1-Click Demo Sign-In (RBAC)",
                "Switch directly into any of the 4 platform roles",
            ):
                with ui.column().classes("w-full gap-2"):
                    for role in (
                        UserRole.CUSTOMER,
                        UserRole.HUB_STAFF,
                        UserRole.SHIPPER,
                        UserRole.ADMINISTRATOR,
                    ):
                        ident, pwd, caption = demos[role]
                        ui.button(
                            caption,
                            on_click=lambda r=role, i=ident, p=pwd: self._submit(r, i, p),
                        ).props(f"outline no-caps color={role.badge_color}").classes(
                            "w-full justify-start"
                        )

    def _hint_text_for(self, role: UserRole) -> str:
        ident, pwd, _ = self.auth_manager.demo_credentials()[role]
        return f"Demo {role.label} credentials: {ident} / {pwd}"

    def _on_role_change(self, role: UserRole) -> None:
        self._selected_role = role
        ident, pwd, _ = self.auth_manager.demo_credentials()[role]
        if self._role_desc_label is not None:
            self._role_desc_label.set_text(role.description)
        if self._contact_in is not None:
            self._contact_in.value = ident
        if self._pwd_in is not None:
            self._pwd_in.value = pwd
        if self._register_btn is not None:
            self._register_btn.visible = role is UserRole.CUSTOMER
        if self._demo_hint_label is not None:
            self._demo_hint_label.set_text(self._hint_text_for(role))

    def _submit(self, role: UserRole, identifier: str, password: str) -> None:
        try:
            session = self.auth_manager.authenticate(role, identifier, password)
            self.show_success(f"Signed in as {session.role.label}: {session.full_name}")
            if self.on_login:
                self.on_login(session)
        except ValueError as exc:
            self.show_error(str(exc))
