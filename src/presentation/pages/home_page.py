"""Home page for SaigonBite with RBAC-aware call-to-action buttons (author: 524H0003)."""
from __future__ import annotations

from typing import Callable, Optional

from nicegui import ui

from ..components.base_page import BasePage
from ..components.layout import Layout
from ..components.ui_components import Card
from ..rbac_enums import UserRole


class HomePage(BasePage):
    """Home/Landing page tailored to the visitor's active RBAC role."""

    def __init__(
        self,
        layout: Layout,
        is_signed_in: Optional[Callable[[], bool]] = None,
        current_role: Optional[UserRole] = None,
    ):
        super().__init__(layout)
        self._is_signed_in = is_signed_in or (lambda: current_role is not None)
        self._current_role = current_role

    def _primary_action(self) -> tuple[str, str, str]:
        """Return (label, route, icon) for primary hero button."""
        if self._current_role is UserRole.HUB_STAFF:
            return ("Open Kitchen KDS", "/kitchen", "soup_kitchen")
        if self._current_role is UserRole.SHIPPER:
            return ("Open Shipper Dispatch", "/shipper", "two_wheeler")
        if self._current_role is UserRole.ADMINISTRATOR:
            return ("Management Reports", "/reports", "analytics")
        if self._is_signed_in():
            return ("Order Now", "/menu", "shopping_cart")
        return ("Order Now", "/register", "shopping_cart")

    def _secondary_action(self) -> tuple[str, str, str]:
        """Return (label, route, icon) for secondary hero button."""
        if self._current_role is UserRole.HUB_STAFF:
            return ("Brand Catalog", "/catalog", "storefront")
        if self._current_role is UserRole.SHIPPER:
            return ("My Profile", "/profile", "badge")
        if self._current_role is UserRole.ADMINISTRATOR:
            return ("Brand Catalog", "/catalog", "storefront")
        if self._current_role is UserRole.CUSTOMER:
            return ("My Addresses", "/addresses", "location_on")
        return ("View Menu", "/menu", "menu_book")

    def build(self) -> None:
        """Build the home page."""
        primary_label, primary_route, primary_icon = self._primary_action()
        secondary_label, secondary_route, secondary_icon = self._secondary_action()

        with ui.column().classes('w-full max-w-4xl mx-auto gap-8'):
            # Hero section
            with ui.column().classes('text-center gap-4 py-12'):
                ui.icon('restaurant').classes('text-8xl text-primary')
                ui.label('SaigonBite').classes('text-h1 font-bold')
                ui.label('Authentic Vietnamese Food Delivery').classes('text-h5 text-gray-600')
                ui.label(
                    'Fresh ingredients, traditional recipes, delivered to your door'
                ).classes('text-body1 text-gray-500 max-w-2xl mx-auto')

                with ui.row().classes('justify-center gap-4 mt-4'):
                    ui.button(
                        primary_label,
                        on_click=lambda r=primary_route: ui.navigate.to(r),
                        icon=primary_icon,
                    ).classes('bg-primary text-white text-lg px-8 py-3')
                    ui.button(
                        secondary_label,
                        on_click=lambda r=secondary_route: ui.navigate.to(r),
                        icon=secondary_icon,
                    ).props('outline').classes('text-primary text-lg px-8 py-3')

            # Features
            with ui.row().classes('w-full gap-4'):
                features = [
                    ('local_dining', 'Authentic Flavors', 'Traditional Vietnamese recipes from local chefs'),
                    ('delivery_dining', 'Fast Delivery', 'Hot meals delivered in under 45 minutes'),
                    ('verified', 'Quality Guaranteed', 'Fresh ingredients sourced daily from local markets'),
                    ('support_agent', '24/7 Support', 'Customer service available anytime you need'),
                ]

                for icon, title, desc in features:
                    with ui.column().classes('flex-1'):
                        with Card(title, desc, classes='w-full p-6 h-full text-center'):
                            ui.icon(icon).classes('text-4xl text-primary mb-2')

            # CTA
            with Card('', '', classes='w-full p-8 bg-primary text-white text-center'):
                if self._current_role is None:
                    ui.label('Ready to Order or Manage Operations?').classes('text-h5 mb-2')
                    ui.label(
                        'Sign in as Customer, Hub Staff, Shipper, or Administrator to access your workspace'
                    ).classes('text-body1 mb-4 opacity-90')
                    ui.button(
                        'Sign In / Choose Role',
                        on_click=lambda: ui.navigate.to('/login'),
                        icon='arrow_forward',
                    ).classes('bg-white text-primary px-8 py-3')
                else:
                    ui.label(f'Signed in as {self._current_role.label}').classes('text-h5 mb-2')
                    ui.label(self._current_role.description).classes('text-body1 mb-4 opacity-90')
                    ui.button(
                        primary_label,
                        on_click=lambda r=primary_route: ui.navigate.to(r),
                        icon='arrow_forward',
                    ).classes('bg-white text-primary px-8 py-3')
