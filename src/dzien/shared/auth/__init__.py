"""Optional account (Supabase Auth). Without keys the app runs in local mode."""

from dzien.shared.auth.context import LOCAL_ONLY, AuthContext, AuthState, use_auth
from dzien.shared.auth.supabase_auth import (
    AuthError,
    AuthErrorKind,
    AuthSession,
    SupabaseAuthClient,
)
from dzien.shared.auth.validation import PASSWORD_MIN_LENGTH, Credentials

__all__ = [
    "LOCAL_ONLY",
    "PASSWORD_MIN_LENGTH",
    "AuthContext",
    "AuthError",
    "AuthErrorKind",
    "AuthSession",
    "AuthState",
    "Credentials",
    "SupabaseAuthClient",
    "use_auth",
]
