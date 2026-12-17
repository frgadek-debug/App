"""ElementDnia: the single timeline entity behind the Today screen and the calendar."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, time
from enum import StrEnum


class DayItemType(StrEnum):
    WORKOUT = "workout"
    MEAL = "meal"
    PREP = "prep"
    HABIT = "habit"
    TASK = "task"


class DayItemStatus(StrEnum):
    PLANNED = "planned"
    DONE = "done"
    SKIPPED = "skipped"


@dataclass(frozen=True, slots=True)
class DayItem:
    id: str
    day: date
    type: DayItemType
    title: str
    status: DayItemStatus
    start_time: time | None = None
    end_time: time | None = None

    @property
    def is_done(self) -> bool:
        return self.status is DayItemStatus.DONE


@dataclass(frozen=True, slots=True)
class NewTask:
    title: str
    start_time: time | None
