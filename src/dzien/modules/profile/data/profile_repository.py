"""Profile row (body data and goal). One row per user."""

from __future__ import annotations

from dzien.shared.body import Goal
from dzien.shared.dates import now_iso
from dzien.shared.db import Database, new_record_fields


def get_goal(db: Database, user_id: str) -> Goal | None:
    row = db.query_one(
        "SELECT goal FROM profiles WHERE user_id = ? AND deleted_at IS NULL", (user_id,)
    )
    if row is None or row["goal"] is None:
        return None
    return Goal(row["goal"])


def save_goal(db: Database, user_id: str, goal: Goal) -> None:
    updated = db.execute(
        "UPDATE profiles SET goal = ?, updated_at = ? WHERE user_id = ? AND deleted_at IS NULL",
        (goal, now_iso(), user_id),
    )
    if updated:
        return
    fields = new_record_fields(user_id)
    db.execute(
        """INSERT INTO profiles (id, user_id, created_at, updated_at, goal)
           VALUES (?, ?, ?, ?, ?)""",
        (fields["id"], fields["user_id"], fields["created_at"], fields["updated_at"], goal),
    )
