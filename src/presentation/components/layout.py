"""Base layout component with navigation for SaigonBite (author: 524H0003)."""
from __future__ import annotations

from nicegui import ui
from typing import Callable, Optional


class Layout:
    """Main application layout with header, navigation, and content area."""

    def __init__(
        self,
        title: str = 'SaigonBite',
        on_logout: Optional[Callable] = None,
        current_route: str = '/',
    ):
        self.title = title
        self._on_logout = on_logout
        self._nav_items: list[tuple[str, str, Callable]] = []  # (label, route, handler)
        self._current_route: str = current_route
        self._content_container: Optional[ui.element] = None
        self._user_info: Optional[dict] = None
        self._header_role_badge: Optional[ui.element] = None

    def add_nav_item(self, label: str, route: str, handler: Callable) -> None:
        """Add a navigation item."""
        self._nav_items.append((label, route, handler))

    def set_user_info(self, user_info: dict) -> None:
        """Set current user info for display in header."""
        self._user_info = user_info
        self._update_header()

    def clear_user_info(self) -> None:
        """Clear user info."""
        self._user_info = None
        self._update_header()

    def _update_header(self) -> None:
        """Update header with user info and RBAC role badge if available."""
        if hasattr(self, '_header_user_label') and self._header_user_label:
            if self._user_info:
                self._header_user_label.set_text(str(self._user_info.get("name", "User")))
                self._header_user_label.visible = True
                if self._header_role_badge is not None:
                    role_name = str(self._user_info.get("role", ""))
                    badge_color = str(self._user_info.get("badge_color", "primary"))
                    if role_name:
                        self._header_role_badge.set_text(role_name)
                        self._header_role_badge.props(f"color={badge_color}")
                        self._header_role_badge.visible = True
                    else:
                        self._header_role_badge.visible = False
            else:
                self._header_user_label.visible = False
                if self._header_role_badge is not None:
                    self._header_role_badge.visible = False
        self._update_auth_buttons()

    def build(self) -> ui.element:
        """Build the layout structure."""
        # Header (must be top-level)
        with ui.header().classes('bg-white shadow-sm border-b border-gray-200') as header:
            with ui.row().classes('w-full max-w-7xl mx-auto px-4 py-3 items-center justify-between'):
                # Logo/Brand
                ui.label(self.title).classes('text-xl font-bold text-primary')
                
                # Navigation
                with ui.row().classes('gap-6 items-center') as nav_row:
                    for label, route, handler in self._nav_items:
                        is_active = route == self._current_route
                        btn = ui.button(label, on_click=lambda r=route, h=handler: self._navigate(r, h))
                        btn.props('flat dense')
                        btn.classes(f'text-sm font-medium {"text-primary" if is_active else "text-gray-600 hover:text-primary"}')
                    
                    # User info / auth buttons
                    with ui.row().classes('gap-2 items-center') as self._auth_area:
                        self._header_role_badge = ui.badge('', color='primary').classes(
                            'text-xs font-semibold px-2 py-0.5'
                        )
                        self._header_role_badge.visible = False

                        self._header_user_label = ui.button('', on_click=lambda: self._navigate('/profile', None))
                        self._header_user_label.props('flat dense no-caps icon=account_circle')
                        self._header_user_label.classes('text-sm text-primary')
                        self._header_user_label.visible = False
                        
                        self._login_btn = ui.button('Login', on_click=lambda: self._navigate('/login', None))
                        self._login_btn.props('flat dense')
                        self._login_btn.classes('text-sm text-primary')
                        
                        self._register_btn = ui.button('Register', on_click=lambda: self._navigate('/register', None))
                        self._register_btn.props('outline dense')
                        self._register_btn.classes('text-sm')
                        
                        self._logout_btn = ui.button('Logout', on_click=self._handle_logout)
                        self._logout_btn.props('flat dense')
                        self._logout_btn.classes('text-sm text-red-600')
                        self._logout_btn.visible = False

        # Main content area (must be top-level)
        with ui.column().classes('w-full max-w-7xl mx-auto px-4 py-6 flex-1') as self._content_container:
            pass  # Content will be injected here

        # Footer (must be top-level)
        with ui.footer().classes('bg-white border-t border-gray-200') as footer:
            with ui.row().classes('w-full max-w-7xl mx-auto px-4 py-3 justify-center'):
                ui.label('© 2026 SaigonBite - Online Food Delivery Hub Platform').classes('text-sm text-gray-500')

        self._update_header()
        self._update_auth_buttons()
        return self._content_container

    def _navigate(self, route: str, handler: Optional[Callable]) -> None:
        """Navigate to a route."""
        self._current_route = route
        if handler:
            handler()
        else:
            ui.navigate.to(route)

    def _handle_logout(self) -> None:
        """Handle logout."""
        self.clear_user_info()
        self._current_route = '/'
        if self._on_logout:
            self._on_logout()
        else:
            ui.navigate.to('/')

    def _update_auth_buttons(self) -> None:
        """Update auth button visibility based on user state."""
        if hasattr(self, '_login_btn'):
            if self._user_info:
                self._login_btn.visible = False
                self._register_btn.visible = False
                self._logout_btn.visible = True
            else:
                self._login_btn.visible = True
                self._register_btn.visible = True
                self._logout_btn.visible = False

    def set_content(self, content_builder: Callable) -> None:
        """Set the main content area."""
        if self._content_container:
            self._content_container.clear()
            with self._content_container:
                content_builder()

    @property
    def current_route(self) -> str:
        return self._current_route

    @property
    def content_container(self) -> Optional[ui.element]:
        return self._content_container