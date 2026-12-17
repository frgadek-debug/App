import asyncio
import json
from pathlib import Path

import httpx
import pytest
from pydantic import ValidationError

from dzien.shared.auth import (
    PASSWORD_MIN_LENGTH,
    AuthError,
    AuthErrorKind,
    Credentials,
    SupabaseAuthClient,
)
from dzien.shared.config import SupabaseConfig, load_supabase_config
from dzien.shared.i18n.pl import PL
from dzien.shared.validation import ValidationCode, field_errors, message_for

CONFIG = SupabaseConfig(url="https://example.supabase.co", anon_key="anon")


def test_credentials_normalize_email():
    creds = Credentials(email="  Filip@Example.COM ", password="x" * PASSWORD_MIN_LENGTH)
    assert creds.email == "filip@example.com"


def test_credentials_errors_are_translated():
    with pytest.raises(ValidationError) as caught:
        Credentials(email="nie-email", password="123")
    errors = field_errors(caught.value)
    assert errors["email"].code is ValidationCode.EMAIL
    assert errors["password"].code is ValidationCode.PASSWORD_MIN
    assert message_for(PL, errors["password"]) == "Hasło musi mieć co najmniej 8 znaków."


def _client(handler: httpx.MockTransport) -> SupabaseAuthClient:
    return SupabaseAuthClient(CONFIG, transport=handler)


def test_sign_in_returns_session():
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/auth/v1/token"
        assert request.headers["apikey"] == "anon"
        body = {"access_token": "a", "refresh_token": "r", "user": {"id": "u1", "email": "f@x.pl"}}
        return httpx.Response(200, json=body)

    session = asyncio.run(_client(httpx.MockTransport(handler)).sign_in("f@x.pl", "secret123"))
    assert session.user_id == "u1"
    assert session.access_token == "a"


def test_sign_in_wrong_password():
    transport = httpx.MockTransport(lambda _: httpx.Response(400, json={"error": "invalid_grant"}))
    with pytest.raises(AuthError) as caught:
        asyncio.run(_client(transport).sign_in("f@x.pl", "wrong-pass"))
    assert caught.value.kind is AuthErrorKind.INVALID_CREDENTIALS


def test_sign_up_waiting_for_email_confirmation():
    transport = httpx.MockTransport(lambda _: httpx.Response(200, json={"id": "u1"}))
    assert asyncio.run(_client(transport).sign_up("f@x.pl", "secret123")) is None


def test_network_error():
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("offline", request=request)

    with pytest.raises(AuthError) as caught:
        asyncio.run(_client(httpx.MockTransport(handler)).sign_in("f@x.pl", "secret123"))
    assert caught.value.kind is AuthErrorKind.NETWORK


def test_config_from_file_and_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.delenv("DZIEN_SUPABASE_URL", raising=False)
    monkeypatch.delenv("DZIEN_SUPABASE_ANON_KEY", raising=False)
    missing = tmp_path / "missing.json"
    assert load_supabase_config(missing) is None
    file = tmp_path / "dzien_config.json"
    file.write_text(
        json.dumps({"supabase_url": "https://p.supabase.co/", "supabase_anon_key": "k"})
    )
    assert load_supabase_config(file) == SupabaseConfig("https://p.supabase.co", "k")
    monkeypatch.setenv("DZIEN_SUPABASE_URL", "https://env.supabase.co")
    monkeypatch.setenv("DZIEN_SUPABASE_ANON_KEY", "e")
    assert load_supabase_config(missing) == SupabaseConfig("https://env.supabase.co", "e")
