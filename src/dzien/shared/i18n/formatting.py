"""Locale-aware date formatting built on the typed strings (no OS locale needed)."""

from __future__ import annotations

from datetime import date

from dzien.shared.dates import DayPeriod
from dzien.shared.i18n.strings import Strings


def weekday_short(s: Strings, day: date) -> str:
    return s.date.weekdays_short[day.isoweekday() - 1]


def weekday_long(s: Strings, day: date) -> str:
    return s.date.weekdays_long[day.isoweekday() - 1]


def day_long(s: Strings, day: date) -> str:
    """For example "poniedziałek, 14 grudnia" or "Monday, December 14"."""
    return s.date.day_long.format(
        weekday=weekday_long(s, day), day=day.day, month=s.date.months_genitive[day.month - 1]
    )


def month_title(s: Strings, day: date) -> str:
    """For example "Grudzień 2026"."""
    return s.date.month_title.format(month=s.date.months[day.month - 1], year=day.year)


def greeting(s: Strings, period: DayPeriod) -> str:
    match period:
        case DayPeriod.MORNING:
            return s.greeting.morning
        case DayPeriod.AFTERNOON:
            return s.greeting.afternoon
        case DayPeriod.EVENING:
            return s.greeting.evening
