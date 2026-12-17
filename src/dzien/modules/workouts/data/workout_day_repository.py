"""Workouts planned on a day (day items of type "workout")."""

from __future__ import annotations

from datetime import date

from dzien.shared.dates import to_key
from dzien.shared.db import Database


def planned_workouts_count(db: Database, user_id: str, day: date) -> int:
    return db.scalar_int(
        """SELECT COUNT(*) FROM day_items
           WHERE user_id = ? AND date = ? AND type = 'workout' AND deleted_at IS NULL""",
        (user_id, to_key(day)),
    )
