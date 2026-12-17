"""Shared date model.

Every record that belongs to a calendar day stores its day as an ISO date string
("YYYY-MM-DD") interpreted in the user's local time zone. Moments in time
(created_at, finished_at, ...) are stored as ISO 8601 UTC strings. Keeping both apart
makes "what happened on a given day" a plain string comparison, independent of offsets.
"""

from __future__ import annotations

import re
from datetime import UTC, date, datetime, time, timedelta
from enum import StrEnum

_TIME_PATTERN = re.compile(r"^([01]\d|2[0-3]):([0-5]\d)$")


def to_key(day: date) -> str:
    """Formats a calendar day as the stored key "YYYY-MM-DD"."""
    return day.isoformat()


def parse_key(key: str) -> date:
    """Parses a stored day key. Raises ValueError for anything but "YYYY-MM-DD"."""
    if len(key) != 10:
        raise ValueError(f"Invalid date key: {key!r}")
    return date.fromisoformat(key)


def is_date_key(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parse_key(value)
    except ValueError:
        return False
    return True


def today(now: datetime | None = None) -> date:
    """Current calendar day in the device's local time zone."""
    return (now or datetime.now()).date()


def iso_weekday(day: date) -> int:
    """ISO weekday: 1 = Monday ... 7 = Sunday."""
    return day.isoweekday()


def start_of_week(day: date) -> date:
    """Monday of the week containing `day`."""
    return day - timedelta(days=day.isoweekday() - 1)


def week_days(day: date) -> list[date]:
    """The 7 days (Monday to Sunday) of the week containing `day`."""
    monday = start_of_week(day)
    return [monday + timedelta(days=offset) for offset in range(7)]


def start_of_month(day: date) -> date:
    return day.replace(day=1)


def add_months(day: date, months: int) -> date:
    """First day of the month `months` away from the month of `day`."""
    index = day.year * 12 + (day.month - 1) + months
    return date(index // 12, index % 12 + 1, 1)


def is_same_month(a: date, b: date) -> bool:
    return (a.year, a.month) == (b.year, b.month)


def month_grid(day: date) -> list[list[date]]:
    """Monday-first weeks covering the whole month of `day`.

    Days from adjacent months are included so every row has 7 days.
    """
    first = start_of_month(day)
    weeks: list[list[date]] = []
    cursor = start_of_week(first)
    while True:
        weeks.append([cursor + timedelta(days=offset) for offset in range(7)])
        cursor += timedelta(days=7)
        if not is_same_month(cursor, first):
            return weeks


def parse_time_of_day(value: str) -> time | None:
    """Parses "HH:MM" (24h). Returns None when the text is not a valid time."""
    match = _TIME_PATTERN.match(value.strip())
    if match is None:
        return None
    return time(int(match.group(1)), int(match.group(2)))


def format_time_of_day(value: time) -> str:
    return value.strftime("%H:%M")


def now_iso(now: datetime | None = None) -> str:
    """Current moment as an ISO 8601 UTC string, used for created_at/updated_at."""
    moment = now or datetime.now(UTC)
    return moment.astimezone(UTC).isoformat(timespec="milliseconds").replace("+00:00", "Z")


class DayPeriod(StrEnum):
    MORNING = "morning"
    AFTERNOON = "afternoon"
    EVENING = "evening"


def day_period(now: datetime | None = None) -> DayPeriod:
    hour = (now or datetime.now()).hour
    if hour < 12:
        return DayPeriod.MORNING
    if hour < 18:
        return DayPeriod.AFTERNOON
    return DayPeriod.EVENING


def device_time_zone() -> str:
    """Best-effort name of the device time zone (for example "CET")."""
    return datetime.now().astimezone().tzname() or "UTC"
