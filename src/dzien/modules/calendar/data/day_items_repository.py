"""Day items in SQLite. Every query is scoped to the user and skips soft-deleted rows."""

from __future__ import annotations

import sqlite3
from datetime import date, time

from dzien.modules.calendar.domain.day_item import DayItem, DayItemStatus, DayItemType, NewTask
from dzien.shared.dates import format_time_of_day, now_iso, parse_key, parse_time_of_day, to_key
from dzien.shared.db import Database, new_record_fields


def list_day_items(db: Database, user_id: str, day: date) -> list[DayItem]:
    """Timed items first (by start time), then "any time" items in creation order."""
    rows = db.query(
        """SELECT * FROM day_items
           WHERE user_id = ? AND date = ? AND deleted_at IS NULL
           ORDER BY start_time IS NULL, start_time, created_at""",
        (user_id, to_key(day)),
    )
    return [_from_row(row) for row in rows]


def count_by_date(db: Database, user_id: str, start: date, end: date) -> dict[date, int]:
    """Number of items per day in [start, end] (calendar dots)."""
    rows = db.query(
        """SELECT date, COUNT(*) AS total FROM day_items
           WHERE user_id = ? AND date BETWEEN ? AND ? AND deleted_at IS NULL
           GROUP BY date""",
        (user_id, to_key(start), to_key(end)),
    )
    return {parse_key(str(row["date"])): int(row["total"]) for row in rows}


def create_task(db: Database, user_id: str, day: date, task: NewTask) -> str:
    fields = new_record_fields(user_id)
    db.execute(
        """INSERT INTO day_items (id, user_id, created_at, updated_at, date, start_time,
               type, title, status)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (
            fields["id"],
            fields["user_id"],
            fields["created_at"],
            fields["updated_at"],
            to_key(day),
            _time_text(task.start_time),
            DayItemType.TASK,
            task.title,
            DayItemStatus.PLANNED,
        ),
    )
    return fields["id"]


def set_status(db: Database, user_id: str, item_id: str, status: DayItemStatus) -> None:
    timestamp = now_iso()
    db.execute(
        """UPDATE day_items SET status = ?, completed_at = ?, updated_at = ?
           WHERE id = ? AND user_id = ? AND deleted_at IS NULL""",
        (status, timestamp if status is DayItemStatus.DONE else None, timestamp, item_id, user_id),
    )


def _time_text(value: time | None) -> str | None:
    return format_time_of_day(value) if value is not None else None


def _parse_time(value: object) -> time | None:
    return parse_time_of_day(value) if isinstance(value, str) else None


def _from_row(row: sqlite3.Row) -> DayItem:
    return DayItem(
        id=str(row["id"]),
        day=parse_key(str(row["date"])),
        type=DayItemType(row["type"]),
        title=str(row["title"]),
        status=DayItemStatus(row["status"]),
        start_time=_parse_time(row["start_time"]),
        end_time=_parse_time(row["end_time"]),
    )
