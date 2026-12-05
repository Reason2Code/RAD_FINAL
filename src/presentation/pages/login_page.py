"""Customer login page for UC #1 / UC #3 session entry (author: 524H0003, hotfix: 524H0023)."""
from __future__ import annotations

from typing import Callable, Optional

from nicegui import ui

from ...controllers.customer_controller import CustomerAccountController
from ..components.base_page import BasePage
from ..components.layout import Layout
from ..components.ui_components import Card


class LoginPage(BasePage):
    """Sign-in page supporting existing local/tourist accounts and 1-click demo login."""

    def __init__(
        self,
        layout: Layout,
        controller: CustomerAccountController,
        on_login: Optional[Callable] = None,
    ):
        super().__init__(layout)
        self.controller = controller
        self.on_login = on_login

    def build(self) -> None:
        with ui.column().classes("w-full max-w-md mx-auto gap-6"):
            with Card("Sign In to SaigonBite", "Use your registered phone (+84) or tourist email"):
                contact_in = ui.input("Phone or Email", value="0901234567").classes("w-full")
                pwd_in = ui.input("Password", value="demo123", password=True).classes("w-full")

                with ui.row().classes("w-full justify-between items-center mt-4"):
                    ui.button(
                        "Create Account",
                        on_click=lambda: ui.navigate.to("/register"),
                    ).props("flat")
                    ui.button(
                        "Sign In",
                        on_click=lambda: self._submit(contact_in.value, pwd_in.value),
                    ).classes("bg-primary text-white")

                ui.separator().classes("my-3")
                ui.label("Demo Account: 0901234567 / demo123").classes("text-xs text-gray-500")
                ui.button(
                    "Quick Demo Sign-In (Nguyen Van A)",
                    on_click=lambda: self._submit("0901234567", "demo123"),
                ).props("outline").classes("w-full mt-1")

    def _submit(self, contact: str, password: str) -> None:
        try:
            customer = self.controller.login(contact, password)
            self.show_success(f"Welcome back, {customer.full_name}!")
            if self.on_login:
                self.on_login(customer)
        except ValueError as exc:
            self.show_error(str(exc))
