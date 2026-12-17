"""Reads and writes the single preferences row of a user."""

from __future__ import annotations

import json
import sqlite3

from dzien.shared.dates import device_time_zone, now_iso
from dzien.shared.db import Database, new_record_fields
from dzien.shared.preferences.models import (
    ALL_MODULES,
    AppModule,
    ColorSchemePreference,
    Language,
    Preferences,
    UnitSystem,
)
from dzien.shared.theme.tokens import StyleVariant


def load_or_create(db: Database, user_id: str) -> Preferences:
    """Returns the user's preferences, creating the row with defaults on first launch."""
    row = db.query_one(
        "SELECT * FROM preferences WHERE user_id = ? AND deleted_at IS NULL", (user_id,)
    )
    if row is not None:
        return _from_row(row)
    defaults = Preferences(time_zone=device_time_zone())
    fields = new_record_fields(user_id)
    db.execute(
        """INSERT INTO preferences (id, user_id, created_at, updated_at, language, color_scheme,
               style_variant, unit_system, time_zone, enabled_modules)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (
            fields["id"],
            fields["user_id"],
            fields["created_at"],
            fields["updated_at"],
            defaults.language,
            defaults.color_scheme,
            defaults.style_variant,
            defaults.unit_system,
            defaults.time_zone,
            _modules_json(defaults.enabled_modules),
        ),
    )
    return defaults


def save(db: Database, user_id: str, preferences: Preferences) -> None:
    db.execute(
        """UPDATE preferences SET language = ?, color_scheme = ?, style_variant = ?,
               unit_system = ?, time_zone = ?, enabled_modules = ?,
               onboarding_completed_at = ?, updated_at = ?
           WHERE user_id = ? AND deleted_at IS NULL""",
        (
            preferences.language,
            preferences.color_scheme,
            preferences.style_variant,
            preferences.unit_system,
            preferences.time_zone,
            _modules_json(preferences.enabled_modules),
            preferences.onboarding_completed_at,
            now_iso(),
            user_id,
        ),
    )


def _modules_json(modules: tuple[AppModule, ...]) -> str:
    return json.dumps([str(module) for module in modules])


def _parse_modules(raw: str) -> tuple[AppModule, ...]:
    try:
        values: object = json.loads(raw)
    except json.JSONDecodeError:
        return ALL_MODULES
    if not isinstance(values, list):
        return ALL_MODULES
    known = {module.value for module in AppModule}
    items: list[object] = list(values)  # pyright: ignore[reportUnknownArgumentType]
    return tuple(AppModule(item) for item in items if isinstance(item, str) and item in known)


def _from_row(row: sqlite3.Row) -> Preferences:
    return Preferences(
        language=Language(row["language"]),
        color_scheme=ColorSchemePreference(row["color_scheme"]),
        style_variant=StyleVariant(row["style_variant"]),
        unit_system=UnitSystem(row["unit_system"]),
        time_zone=str(row["time_zone"]),
        enabled_modules=_parse_modules(str(row["enabled_modules"])),
        onboarding_completed_at=row["onboarding_completed_at"],
    )
