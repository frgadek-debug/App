"""Startup: open the database, migrate it and load what the first frame needs."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from dzien.shared.auth import SupabaseAuthClient
from dzien.shared.config import load_supabase_config
from dzien.shared.db import LOCAL_USER_ID, Database, default_database_path, migrate
from dzien.shared.preferences import Preferences, repository
from dzien.shared.services import AppServices


@dataclass(frozen=True, slots=True)
class Bootstrap:
    services: AppServices
    preferences: Preferences
    auth_client: SupabaseAuthClient | None


def bootstrap(database_path: Path | str | None = None) -> Bootstrap:
    db = Database.open(database_path or default_database_path())
    migrate(db)
    user_id = LOCAL_USER_ID
    preferences = repository.load_or_create(db, user_id)
    config = load_supabase_config()
    return Bootstrap(
        services=AppServices(db=db, user_id=user_id),
        preferences=preferences,
        auth_client=SupabaseAuthClient(config) if config else None,
    )
