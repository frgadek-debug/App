"""Nawyk: daily or on selected weekdays, ticked off once per day."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import date

ALL_WEEKDAYS: tuple[int, ...] = (1, 2, 3, 4, 5, 6, 7)


@dataclass(frozen=True, slots=True)
class Habit:
    id: str
    name: str
    icon: str
    color_key: str
    weekdays: tuple[int, ...]
    """ISO weekdays (1 = Monday). All 7 = daily."""
    target_value: float | None = None
    target_unit: str | None = None


@dataclass(frozen=True, slots=True)
class HabitForDay:
    habit: Habit
    done: bool


def is_scheduled_on(weekdays: tuple[int, ...], day: date) -> bool:
    return day.isoweekday() in weekdays


def parse_weekdays(raw: str) -> tuple[int, ...]:
    """Reads the stored JSON list, ignoring anything that is not an ISO weekday."""
    try:
        values: object = json.loads(raw)
    except json.JSONDecodeError:
        return ALL_WEEKDAYS
    if not isinstance(values, list):
        return ALL_WEEKDAYS
    items: list[object] = list(values)  # pyright: ignore[reportUnknownArgumentType]
    return tuple(sorted({v for v in items if isinstance(v, int) and 1 <= v <= 7}))
