from datetime import date

from dzien.modules.habits.data import habits_repository as repo
from dzien.modules.habits.domain.habit import is_scheduled_on, parse_weekdays
from dzien.shared.db import Database

MONDAY = date(2026, 12, 14)
TUESDAY = date(2026, 12, 15)


def test_schedule_by_iso_weekday():
    assert is_scheduled_on((1, 3, 5), MONDAY)
    assert not is_scheduled_on((1, 3, 5), TUESDAY)


def test_parse_weekdays_ignores_garbage():
    assert parse_weekdays('[3, 1, 9, 1, "x"]') == (1, 3)
    assert parse_weekdays("not json") == (1, 2, 3, 4, 5, 6, 7)


def test_list_for_day_and_toggle(db: Database, user_id: str):
    water = repo.create_habit(db, user_id, "Woda", "water")
    repo.create_habit(db, user_id, "Siłownia", "gym", weekdays=(1, 3, 5))
    assert [h.habit.name for h in repo.list_for_day(db, user_id, TUESDAY)] == ["Woda"]

    repo.set_done(db, user_id, water, MONDAY, True)
    monday = {h.habit.name: h.done for h in repo.list_for_day(db, user_id, MONDAY)}
    assert monday == {"Woda": True, "Siłownia": False}

    repo.set_done(db, user_id, water, MONDAY, False)
    assert not repo.list_for_day(db, user_id, MONDAY)[0].done
    repo.set_done(db, user_id, water, MONDAY, True)
    assert repo.list_for_day(db, user_id, MONDAY)[0].done
    assert db.scalar_int("SELECT COUNT(*) FROM habit_completions") == 1
