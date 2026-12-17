"""Account state for components: `use_auth()`."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from dataclasses import dataclass

import flet as ft

from dzien.shared.auth.supabase_auth import AuthSession


@dataclass(frozen=True, slots=True)
class AuthState:
    configured: bool
    """False when no Supabase keys are set: the app runs in local mode only."""
    session: AuthSession | None
    sign_in: Callable[[str, str], Awaitable[None]]
    sign_up: Callable[[str, str], Awaitable[bool]]
    """Returns True when signed in, False when e-mail confirmation is pending."""
    sign_out: Callable[[], Awaitable[None]]


async def _sign_in_unavailable(_email: str, _password: str) -> None:
    raise RuntimeError("Sign-in is not configured")


async def _sign_up_unavailable(_email: str, _password: str) -> bool:
    raise RuntimeError("Sign-in is not configured")


async def _sign_out_noop() -> None:
    return None


LOCAL_ONLY = AuthState(
    configured=False,
    session=None,
    sign_in=_sign_in_unavailable,
    sign_up=_sign_up_unavailable,
    sign_out=_sign_out_noop,
)

AuthContext = ft.create_context(LOCAL_ONLY)


def use_auth() -> AuthState:
    return ft.use_context(AuthContext)
