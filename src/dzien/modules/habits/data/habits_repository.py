"""Habits and their daily completions in SQLite."""

from __future__ import annotations

import json
import sqlite3
from datetime import date

from dzien.modules.habits.domain.habit import (
    ALL_WEEKDAYS,
    Habit,
    HabitForDay,
    is_scheduled_on,
    parse_weekdays,
)
from dzien.shared.dates import now_iso, to_key
from dzien.shared.db import Database, new_record_fields


def list_for_day(db: Database, user_id: str, day: date) -> list[HabitForDay]:
    """Active habits scheduled on `day`, with whether each one is already done."""
    rows = db.query(
        """SELECT h.*, c.id AS completion_id FROM habits h
           LEFT JOIN habit_completions c
             ON c.habit_id = h.id AND c.date = ? AND c.deleted_at IS NULL
           WHERE h.user_id = ? AND h.deleted_at IS NULL AND h.archived_at IS NULL
           ORDER BY h.sort_order, h.created_at""",
        (to_key(day), user_id),
    )
    result: list[HabitForDay] = []
    for row in rows:
        habit = _from_row(row)
        if is_scheduled_on(habit.weekdays, day):
            result.append(HabitForDay(habit, row["completion_id"] is not None))
    return result


def create_habit(
    db: Database, user_id: str, name: str, icon: str, weekdays: tuple[int, ...] = ALL_WEEKDAYS
) -> str:
    fields = new_record_fields(user_id)
    db.execute(
        """INSERT INTO habits (id, user_id, created_at, updated_at, name, icon, color_key, weekdays)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        (
            fields["id"],
            fields["user_id"],
            fields["created_at"],
            fields["updated_at"],
            name,
            icon,
            "green",
            json.dumps(list(weekdays)),
        ),
    )
    return fields["id"]


def set_done(db: Database, user_id: str, habit_id: str, day: date, done: bool) -> None:
    """Ticks or un-ticks a habit. Un-ticking soft-deletes the completion so it syncs."""
    key = to_key(day)
    timestamp = now_iso()
    existing = db.query_one(
        "SELECT id FROM habit_completions WHERE habit_id = ? AND date = ? AND user_id = ?",
        (habit_id, key, user_id),
    )
    if existing is not None:
        db.execute(
            "UPDATE habit_completions SET deleted_at = ?, updated_at = ? WHERE id = ?",
            (None if done else timestamp, timestamp, existing["id"]),
        )
        return
    if done:
        fields = new_record_fields(user_id)
        db.execute(
            """INSERT INTO habit_completions (id, user_id, created_at, updated_at, habit_id, date)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (
                fields["id"],
                fields["user_id"],
                fields["created_at"],
                fields["updated_at"],
                habit_id,
                key,
            ),
        )


def _from_row(row: sqlite3.Row) -> Habit:
    target = row["target_value"]
    return Habit(
        id=str(row["id"]),
        name=str(row["name"]),
        icon=str(row["icon"]),
        color_key=str(row["color_key"]),
        weekdays=parse_weekdays(str(row["weekdays"])),
        target_value=float(target) if target is not None else None,
        target_unit=row["target_unit"],
    )
