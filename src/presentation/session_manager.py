"""Client session and cart state store for SaigonBite presentation RBAC."""
from __future__ import annotations

from typing import Callable, Optional
from uuid import uuid4

from ..controllers.cart_item_dto import CartItemDTO
from .user_session import UserSession


class SessionManager:
    """Stores per-client UserSession, shopping cart, and post-login redirect."""

    STORAGE_TOKEN_KEY = "saigonbite_session_token"

    def __init__(self, token_provider: Optional[Callable[[], str]] = None) -> None:
        self._token_provider = token_provider or self._resolve_nicegui_token
        self._fallback_token = uuid4().hex
        self._sessions: dict[str, UserSession] = {}
        self._carts: dict[str, dict[str, CartItemDTO]] = {}
        self._pending_redirects: dict[str, str] = {}

    def _resolve_nicegui_token(self) -> str:
        try:
            from nicegui import app

            storage = app.storage.user
            token = storage.get(self.STORAGE_TOKEN_KEY)
            if not token:
                token = uuid4().hex
                storage[self.STORAGE_TOKEN_KEY] = token
            return str(token)
        except Exception:
            return self._fallback_token

    def _token(self) -> str:
        return self._token_provider()

    def get_session(self) -> Optional[UserSession]:
        """Return the active UserSession for the current client, if signed in."""
        return self._sessions.get(self._token())

    def set_session(self, session: UserSession) -> None:
        """Bind an authenticated UserSession to the current client."""
        self._sessions[self._token()] = session

    def clear_session(self) -> None:
        """Sign out the current client and clear transient state."""
        token = self._token()
        self._sessions.pop(token, None)
        self._pending_redirects.pop(token, None)

    def get_cart(self) -> dict[str, CartItemDTO]:
        """Return the mutable cart mapping (menu_item_id -> CartItemDTO) for this client."""
        return self._carts.setdefault(self._token(), {})

    def clear_cart(self) -> None:
        """Empty the current client's shopping cart."""
        self._carts.pop(self._token(), None)

    def set_redirect_after_login(self, route: Optional[str]) -> None:
        """Record a protected route to resume once the user signs in."""
        token = self._token()
        if route:
            self._pending_redirects[token] = route
        else:
            self._pending_redirects.pop(token, None)

    def pop_redirect_after_login(self) -> Optional[str]:
        """Consume and return any stored post-login redirect route."""
        return self._pending_redirects.pop(self._token(), None)
