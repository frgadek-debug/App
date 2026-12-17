from datetime import date

from dzien.modules.nutrition.data.nutrition_repository import nutrition_day
from dzien.modules.profile.data import profile_repository
from dzien.shared.body import Goal
from dzien.shared.db import Database, new_record_fields


def test_save_goal_inserts_then_updates(db: Database, user_id: str):
    assert profile_repository.get_goal(db, user_id) is None
    profile_repository.save_goal(db, user_id, Goal.STRENGTH)
    profile_repository.save_goal(db, user_id, Goal.FAT_LOSS)
    assert profile_repository.get_goal(db, user_id) is Goal.FAT_LOSS
    assert db.scalar_int("SELECT COUNT(*) FROM profiles") == 1


def _add_goal(db: Database, user_id: str, effective_from: str, kcal: int) -> None:
    f = new_record_fields(user_id)
    db.execute(
        """INSERT INTO daily_goals (id, user_id, created_at, updated_at, effective_from, kcal,
               protein_g, fat_g, carbs_g, water_ml)
           VALUES (?, ?, ?, ?, ?, ?, 150, 70, 250, 2500)""",
        (f["id"], f["user_id"], f["created_at"], f["updated_at"], effective_from, kcal),
    )


def _add_meal(db: Database, user_id: str, day: str, kcal: float) -> None:
    f = new_record_fields(user_id)
    db.execute(
        """INSERT INTO meal_entries (id, user_id, created_at, updated_at, date, meal_slot, name,
               grams, kcal, protein_g, fat_g, carbs_g)
           VALUES (?, ?, ?, ?, ?, 'lunch', 'X', 100, ?, 10, 5, 20)""",
        (f["id"], f["user_id"], f["created_at"], f["updated_at"], day, kcal),
    )


def test_nutrition_day_uses_goal_in_effect_and_sums_meals(db: Database, user_id: str):
    assert nutrition_day(db, user_id, date(2026, 12, 17)).goal is None
    _add_goal(db, user_id, "2026-12-01", 2000)
    _add_goal(db, user_id, "2026-12-20", 2200)
    _add_meal(db, user_id, "2026-12-17", 500)
    _add_meal(db, user_id, "2026-12-17", 250.5)
    _add_meal(db, user_id, "2026-12-18", 900)
    day = nutrition_day(db, user_id, date(2026, 12, 17))
    assert day.goal is not None and day.goal.kcal == 2000
    assert day.totals.kcal == 750.5
    assert day.totals.protein_g == 20
    later = nutrition_day(db, user_id, date(2026, 12, 21))
    assert later.goal is not None and later.goal.kcal == 2200
