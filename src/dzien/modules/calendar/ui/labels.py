"""Translated labels for calendar enums."""

from __future__ import annotations

from dzien.modules.calendar.domain.day_item import DayItemType
from dzien.shared.i18n import Strings


def type_label(s: Strings, item_type: DayItemType) -> str:
    labels = s.day_item_types
    match item_type:
        case DayItemType.WORKOUT:
            return labels.workout
        case DayItemType.MEAL:
            return labels.meal
        case DayItemType.PREP:
            return labels.prep
        case DayItemType.HABIT:
            return labels.habit
        case DayItemType.TASK:
            return labels.task
