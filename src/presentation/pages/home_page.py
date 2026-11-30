"""Home page for SaigonBite (author: 524H0003)."""
from __future__ import annotations

from typing import Callable, Optional

from nicegui import ui

from ..components.base_page import BasePage
from ..components.layout import Layout
from ..components.ui_components import Card, Alert


class HomePage(BasePage):
    """Home/Landing page."""

    def __init__(self, layout: Layout, is_signed_in: Optional[Callable[[], bool]] = None):
        super().__init__(layout)
        self._is_signed_in = is_signed_in or (lambda: False)

    def _order_target(self) -> str:
        """Signed-in customers go to the menu; guests go to registration."""
        return '/menu' if self._is_signed_in() else '/register'

    def build(self) -> None:
        """Build the home page."""
        with ui.column().classes('w-full max-w-4xl mx-auto gap-8'):
            # Hero section
            with ui.column().classes('text-center gap-4 py-12'):
                ui.icon('restaurant').classes('text-8xl text-primary')
                ui.label('SaigonBite').classes('text-h1 font-bold')
                ui.label('Authentic Vietnamese Food Delivery').classes('text-h5 text-gray-600')
                ui.label('Fresh ingredients, traditional recipes, delivered to your door').classes('text-body1 text-gray-500 max-w-2xl mx-auto')
                
                with ui.row().classes('justify-center gap-4 mt-4'):
                    ui.button('Order Now', on_click=lambda: ui.navigate.to(self._order_target()), icon='shopping_cart').classes('bg-primary text-white text-lg px-8 py-3')
                    ui.button('View Menu', on_click=lambda: ui.navigate.to('/menu'), icon='menu_book').props('outline').classes('text-primary text-lg px-8 py-3')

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
                ui.label('Ready to Order?').classes('text-h5 mb-2')
                ui.label('Create an account and start enjoying authentic Vietnamese cuisine today').classes('text-body1 mb-4 opacity-90')
                ui.button('Get Started', on_click=lambda: ui.navigate.to(self._order_target()), icon='arrow_forward').classes('bg-white text-primary px-8 py-3')