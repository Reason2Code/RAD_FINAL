"""Base layout component with navigation for SaigonBite (author: 524H0003)."""
from __future__ import annotations

from nicegui import ui
from typing import Callable, Optional

from .ui_components import Theme


class Layout:
    """Main application layout with header, navigation, and content area - Mobile First."""

    def __init__(
        self,
        title: str = 'SaigonBite',
        on_logout: Optional[Callable] = None,
        current_route: str = '/',
        show_footer: bool = True,
    ):
        self.title = title
        self._on_logout = on_logout
        self._nav_items: list[tuple[str, str, Callable]] = []  # (label, route, handler)
        self._current_route: str = current_route
        self._content_container: Optional[ui.element] = None
        self._user_info: Optional[dict] = None
        self._header_role_badge: Optional[ui.element] = None
        self._show_footer = show_footer
        self._mobile_menu_open = False
        self._mobile_menu_dialog: Optional[ui.element] = None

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

    def _toggle_mobile_menu(self) -> None:
        """Toggle mobile menu dialog."""
        if self._mobile_menu_dialog:
            if self._mobile_menu_open:
                self._mobile_menu_dialog.close()
            else:
                self._mobile_menu_dialog.open()
            self._mobile_menu_open = not self._mobile_menu_open

    def _build_mobile_menu(self) -> None:
        """Build mobile menu dialog."""
        self._mobile_menu_dialog = ui.dialog()
        with self._mobile_menu_dialog, ui.card().classes('w-full max-w-sm p-0'):
            # Header
            with ui.row().classes('w-full items-center justify-between p-4 border-b'):
                ui.label('Menu').classes('text-lg font-semibold')
                ui.button(icon='close', on_click=self._toggle_mobile_menu).props('flat dense round')
            
            # Navigation items
            with ui.column().classes('w-full'):
                for label, route, handler in self._nav_items:
                    is_active = route == self._current_route
                    btn = ui.button(
                        label, 
                        on_click=lambda r=route, h=handler: self._navigate_and_close(r, h)
                    ).props('flat no-caps').classes(
                        f'w-full justify-start px-4 py-3 text-base '
                        f'{"bg-[#F0F3FF] text-[#A33900]" if is_active else "text-gray-700 hover:bg-gray-50"}'
                    )
                
                ui.separator().classes('my-2')
                
                # Auth buttons in mobile menu
                if self._user_info:
                    with ui.row().classes('w-full items-center px-4 py-2'):
                        ui.badge(
                            str(self._user_info.get("role", "")), 
                            color=str(self._user_info.get("badge_color", "primary"))
                        ).classes('text-xs font-semibold px-2 py-0.5')
                        ui.label(str(self._user_info.get("name", "User"))).classes('ml-2 text-sm')
                    
                    ui.button(
                        'Logout', 
                        icon='logout', 
                        on_click=self._handle_logout
                    ).props('flat no-caps color=negative').classes('w-full justify-start px-4 py-3 text-base')
                else:
                    ui.button(
                        'Login', 
                        icon='login', 
                        on_click=lambda: self._navigate_and_close('/login', None)
                    ).props('flat no-caps').classes('w-full justify-start px-4 py-3 text-base')
                    ui.button(
                        'Register', 
                        icon='person_add', 
                        on_click=lambda: self._navigate_and_close('/register', None)
                    ).props('flat no-caps').classes('w-full justify-start px-4 py-3 text-base')

    def _navigate_and_close(self, route: str, handler: Optional[Callable]) -> None:
        """Navigate and close mobile menu."""
        self._toggle_mobile_menu()
        self._navigate(route, handler)

    def build(self) -> ui.element:
        """Build the layout structure - Mobile First."""
        # Build mobile menu dialog
        self._build_mobile_menu()
        
        # Header (must be top-level) - Mobile First: smaller height on mobile
        with ui.header().classes(f'bg-white shadow-sm border-b border-gray-200 {Theme.HEADER_HEIGHT_MOBILE} md:{Theme.HEADER_HEIGHT} overflow-hidden') as header:
            with ui.row(wrap=False).classes(f'{Theme.CONTAINER} items-center justify-between h-full no-wrap gap-2'):
                # Logo/Brand
                ui.button(
                    self.title,
                    on_click=lambda: self._navigate('/', None),
                ).props('flat dense no-caps').classes('text-lg md:text-xl font-bold text-[#b84405] px-1 shrink-0 whitespace-nowrap')

                # Desktop Navigation (collapses to mobile menu below 1024px via sb-desktop-lg)
                with ui.row(wrap=False).classes('sb-desktop-lg flex gap-1 lg:gap-2 xl:gap-3 items-center flex-nowrap no-wrap shrink-0') as nav_row:
                    for label, route, handler in self._nav_items:
                        is_active = route == self._current_route
                        btn = ui.button(label, on_click=lambda r=route, h=handler: self._navigate(r, h))
                        btn.props('flat dense no-caps')
                        btn.classes(
                            f'text-sm font-medium transition-colors whitespace-nowrap shrink-0 '
                            f'{"text-[#A33900]" if is_active else "text-gray-600 hover:text-[#A33900]"}'
                        )

                    # User info / auth buttons (desktop)
                    with ui.row(wrap=False).classes('gap-2 items-center flex-nowrap no-wrap shrink-0 ml-1') as self._auth_area:
                        self._header_role_badge = ui.badge('', color='primary').classes(
                            'text-xs font-semibold px-2 py-0.5 whitespace-nowrap shrink-0'
                        )
                        self._header_role_badge.visible = False

                        self._header_user_label = ui.button('', on_click=lambda: self._navigate('/profile', None))
                        self._header_user_label.props('flat dense no-caps icon=account_circle')
                        self._header_user_label.classes('text-xs xl:text-sm text-[#A33900] whitespace-nowrap shrink-0 max-w-[180px] truncate')
                        self._header_user_label.visible = False

                        self._login_btn = ui.button('Login', on_click=lambda: self._navigate('/login', None))
                        self._login_btn.props('flat dense no-caps')
                        self._login_btn.classes('text-sm text-[#A33900] whitespace-nowrap shrink-0')

                        self._register_btn = ui.button('Register', on_click=lambda: self._navigate('/register', None))
                        self._register_btn.props('outline dense no-caps')
                        self._register_btn.classes('text-sm whitespace-nowrap shrink-0')

                        self._logout_btn = ui.button('Logout', on_click=self._handle_logout, icon='logout')
                        self._logout_btn.props('flat dense no-caps color=negative')
                        self._logout_btn.classes('text-sm whitespace-nowrap shrink-0')
                        self._logout_btn.visible = False

                # Mobile menu button (shown below 1024px via sb-mobile-lg)
                with ui.row(wrap=False).classes('sb-mobile-lg shrink-0'):
                    ui.button(
                        icon='menu',
                        on_click=self._toggle_mobile_menu
                    ).props('flat dense round aria-label="Open navigation menu"').classes('text-[#b84405] p-2')

        # Main content area (must be top-level) - Mobile First: full width on mobile, padded on desktop
        with ui.column().classes(f'{Theme.CONTAINER} py-4 md:py-8 flex-1 w-full') as self._content_container:
            pass  # Content will be injected here

        # Footer (must be top-level) - Mobile First: smaller padding
        if self._show_footer:
            # fixed=False: footer stays attached to the page and scrolls with the content,
            # instead of being pinned to the bottom of the viewport (Quasar default).
            with ui.footer(fixed=False).classes('bg-white border-t border-gray-200') as footer:
                with ui.row().classes(f'{Theme.CONTAINER} py-3 justify-center'):
                    ui.label('© 2026 SaigonBite - Online Food Delivery Hub Platform').classes('text-xs sm:text-sm text-gray-500')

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
                self._header_user_label.visible = True
                self._header_role_badge.visible = True
            else:
                self._login_btn.visible = True
                self._register_btn.visible = True
                self._logout_btn.visible = False
                self._header_user_label.visible = False
                self._header_role_badge.visible = False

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