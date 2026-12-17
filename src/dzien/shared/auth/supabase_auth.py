"""Minimal Supabase Auth (GoTrue) client over HTTPS.

A few REST calls with httpx (already a Flet dependency) instead of the full supabase-py
package keep the Android app small. Sessions live in memory for now; secure storage and
data sync arrive with the account stage.
"""

from __future__ import annotations

import contextlib
from dataclasses import dataclass
from enum import StrEnum

import httpx
from pydantic import BaseModel, ValidationError

from dzien.shared.config import SupabaseConfig

_TIMEOUT_SECONDS = 15.0


class AuthErrorKind(StrEnum):
    INVALID_CREDENTIALS = "invalid_credentials"
    NETWORK = "network"
    UNKNOWN = "unknown"


class AuthError(Exception):
    def __init__(self, kind: AuthErrorKind, detail: str = "") -> None:
        super().__init__(detail or kind.value)
        self.kind = kind


@dataclass(frozen=True, slots=True)
class AuthSession:
    user_id: str
    email: str
    access_token: str
    refresh_token: str


class _User(BaseModel):
    id: str
    email: str | None = None


class _TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    user: _User


class SupabaseAuthClient:
    def __init__(
        self, config: SupabaseConfig, transport: httpx.AsyncBaseTransport | None = None
    ) -> None:
        self._config = config
        self._transport = transport

    async def sign_in(self, email: str, password: str) -> AuthSession:
        data = await self._post(
            "/token?grant_type=password", {"email": email, "password": password}
        )
        return _session_from(data, email)

    async def sign_up(self, email: str, password: str) -> AuthSession | None:
        """Returns None when the project requires e-mail confirmation first."""
        data = await self._post("/signup", {"email": email, "password": password})
        if "access_token" not in data:
            return None
        return _session_from(data, email)

    async def sign_out(self, session: AuthSession) -> None:
        # The local session is dropped either way.
        with contextlib.suppress(AuthError):
            await self._post("/logout", {}, token=session.access_token)

    async def _post(
        self, path: str, body: dict[str, str], token: str | None = None
    ) -> dict[str, object]:
        headers = {"apikey": self._config.anon_key, "Content-Type": "application/json"}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        try:
            async with httpx.AsyncClient(
                timeout=_TIMEOUT_SECONDS, transport=self._transport
            ) as client:
                response = await client.post(
                    f"{self._config.url}/auth/v1{path}", json=body, headers=headers
                )
        except httpx.HTTPError as error:
            raise AuthError(AuthErrorKind.NETWORK, str(error)) from error
        if response.status_code in (400, 401, 422):
            raise AuthError(AuthErrorKind.INVALID_CREDENTIALS, response.text)
        if response.status_code >= 300:
            raise AuthError(AuthErrorKind.UNKNOWN, f"HTTP {response.status_code}")
        if not response.content:
            return {}
        payload: object = response.json()
        if not isinstance(payload, dict):
            raise AuthError(AuthErrorKind.UNKNOWN, "Unexpected response")
        return dict(payload)  # pyright: ignore[reportUnknownArgumentType]


def _session_from(data: dict[str, object], email: str) -> AuthSession:
    try:
        token = _TokenResponse.model_validate(data)
    except ValidationError as error:
        raise AuthError(AuthErrorKind.UNKNOWN, "Unexpected token response") from error
    return AuthSession(
        user_id=token.user.id,
        email=token.user.email or email,
        access_token=token.access_token,
        refresh_token=token.refresh_token,
    )
