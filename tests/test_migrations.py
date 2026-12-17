import sqlite3

import pytest

from dzien.shared.db import LATEST_VERSION, Database, MigrationError, migrate, new_record_fields

EXPECTED_TABLES = {
    "day_items",
    "habits",
    "habit_completions",
    "exercises",
    "workout_plans",
    "workout_plan_days",
    "workout_plan_exercises",
    "workout_sessions",
    "workout_sets",
    "products",
    "recipes",
    "recipe_ingredients",
    "meal_entries",
    "water_entries",
    "profiles",
    "preferences",
    "daily_goals",
    "weight_entries",
}


def test_creates_every_table_with_sync_columns(db: Database):
    tables = {row["name"] for row in db.query("SELECT name FROM sqlite_master WHERE type='table'")}
    assert tables >= EXPECTED_TABLES
    for table in EXPECTED_TABLES:
        columns = {row["name"] for row in db.query(f"PRAGMA table_info({table})")}
        assert {"id", "user_id", "created_at", "updated_at", "deleted_at"} <= columns, table


def test_is_idempotent(db: Database):
    assert db.user_version() == LATEST_VERSION
    assert migrate(db) == 0


def test_refuses_newer_database():
    database = Database.open(":memory:")
    database.execute(f"PRAGMA user_version = {LATEST_VERSION + 1}")
    with pytest.raises(MigrationError):
        migrate(database)


def test_check_constraints_reject_invalid_values(db: Database, user_id: str):
    fields = new_record_fields(user_id)
    with pytest.raises(sqlite3.IntegrityError):
        db.execute(
            """INSERT INTO meal_entries (id, user_id, created_at, updated_at, date, meal_slot,
                   name, grams, kcal, protein_g, fat_g, carbs_g)
               VALUES (?, ?, ?, ?, '2026-12-17', 'lunch', 'Ryż', 100, -5, 1, 1, 1)""",
            (fields["id"], fields["user_id"], fields["created_at"], fields["updated_at"]),
        )
    with pytest.raises(sqlite3.IntegrityError):
        db.execute(
            """INSERT INTO day_items (id, user_id, created_at, updated_at, date, type, title)
               VALUES (?, ?, ?, ?, '2026-12-17', 'task', '   ')""",
            (fields["id"], fields["user_id"], fields["created_at"], fields["updated_at"]),
        )


def test_transaction_rolls_back_on_error(db: Database, user_id: str):
    fields = new_record_fields(user_id)
    with pytest.raises(RuntimeError), db.transaction():
        db.execute(
            """INSERT INTO day_items (id, user_id, created_at, updated_at, date, type, title)
               VALUES (?, ?, ?, ?, '2026-12-17', 'task', 'Test')""",
            (fields["id"], fields["user_id"], fields["created_at"], fields["updated_at"]),
        )
        raise RuntimeError("boom")
    assert db.scalar_int("SELECT COUNT(*) FROM day_items") == 0
