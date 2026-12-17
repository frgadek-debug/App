"""Validation of the "new task" form."""

from __future__ import annotations

from pydantic import BaseModel, field_validator

from dzien.modules.calendar.domain.day_item import NewTask
from dzien.shared.dates import parse_time_of_day
from dzien.shared.validation import ValidationCode, invalid

TASK_TITLE_MAX_LENGTH = 80


class TaskForm(BaseModel):
    title: str
    time: str = ""

    @field_validator("title")
    @classmethod
    def _check_title(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise invalid(ValidationCode.REQUIRED)
        if len(value) > TASK_TITLE_MAX_LENGTH:
            raise invalid(ValidationCode.MAX_LENGTH, max=TASK_TITLE_MAX_LENGTH)
        return value

    @field_validator("time")
    @classmethod
    def _check_time(cls, value: str) -> str:
        value = value.strip()
        if value and parse_time_of_day(value) is None:
            raise invalid(ValidationCode.TIME)
        return value

    def to_new_task(self) -> NewTask:
        return NewTask(
            title=self.title, start_time=parse_time_of_day(self.time) if self.time else None
        )
