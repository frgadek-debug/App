from dataclasses import replace

from dzien.shared.db import Database
from dzien.shared.preferences import (
    ALL_MODULES,
    AppModule,
    ColorSchemePreference,
    Language,
    repository,
)
from dzien.shared.theme import StyleVariant


def test_first_launch_creates_dark_mono_polish_defaults(db: Database, user_id: str):
    prefs = repository.load_or_create(db, user_id)
    assert prefs.language is Language.PL
    assert prefs.color_scheme is ColorSchemePreference.DARK
    assert prefs.style_variant is StyleVariant.MONO
    assert prefs.enabled_modules == ALL_MODULES
    assert db.scalar_int("SELECT COUNT(*) FROM preferences") == 1
    assert repository.load_or_create(db, user_id) == prefs


def test_save_round_trip(db: Database, user_id: str):
    prefs = repository.load_or_create(db, user_id)
    changed = replace(
        prefs,
        language=Language.EN,
        style_variant=StyleVariant.VIVID,
        color_scheme=ColorSchemePreference.SYSTEM,
        enabled_modules=(AppModule.WORKOUTS,),
    )
    repository.save(db, user_id, changed)
    assert repository.load_or_create(db, user_id) == changed


def test_unknown_modules_in_storage_are_ignored(db: Database, user_id: str):
    repository.load_or_create(db, user_id)
    db.execute('UPDATE preferences SET enabled_modules = \'["habits", "chess"]\'')
    assert repository.load_or_create(db, user_id).enabled_modules == (AppModule.HABITS,)
