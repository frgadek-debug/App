"""Nowe zadanie: name and optional time, validated before saving."""

from __future__ import annotations

from datetime import date

import flet as ft
from pydantic import ValidationError

from dzien.modules.calendar.data import day_items_repository as repo
from dzien.modules.calendar.domain.task_form import TASK_TITLE_MAX_LENGTH, TaskForm
from dzien.shared.data import use_mutation
from dzien.shared.hooks import use_value
from dzien.shared.i18n import formatting, use_strings
from dzien.shared.navigation import use_navigator
from dzien.shared.theme import Space, TypeVariant
from dzien.shared.ui import AppText, HeaderAction, LabeledField, PrimaryButton, Screen, ScreenHeader
from dzien.shared.validation import FieldError, field_errors, message_for


@ft.component
def AddTaskScreen(day: date) -> ft.Control:
    s = use_strings()
    nav = use_navigator()
    mutate = use_mutation()
    title, set_title = use_value("")
    time_text, set_time_text = use_value("")
    errors, set_errors = use_value(dict[str, FieldError]())

    def error_text(field: str) -> str | None:
        error = errors.get(field)
        return message_for(s, error) if error else None

    def submit() -> None:
        try:
            form = TaskForm(title=title, time=time_text)
        except ValidationError as error:
            set_errors(field_errors(error))
            return
        set_errors({})
        task = form.to_new_task()
        saved = mutate(
            lambda db, user_id: repo.create_task(db, user_id, day, task), s.add_task.saved
        )
        if saved:
            nav.back()

    return Screen(
        ScreenHeader(
            s.add_task.title,
            left=HeaderAction(ft.Icons.CLOSE, s.common.close, nav.back),
        ),
        [
            AppText(formatting.day_long(s, day), TypeVariant.CAPTION_STRONG, secondary=True),
            LabeledField(
                s.add_task.name,
                title,
                set_title,
                hint=s.add_task.name_placeholder,
                error=error_text("title"),
                max_length=TASK_TITLE_MAX_LENGTH,
                autofocus=True,
            ),
            LabeledField(
                s.add_task.time,
                time_text,
                set_time_text,
                hint=s.add_task.time_placeholder,
                error=error_text("time"),
                keyboard=ft.KeyboardType.DATETIME,
                on_submit=submit,
            ),
            AppText(s.add_task.other_types_soon, TypeVariant.CAPTION, secondary=True),
        ],
        bottom=PrimaryButton(s.add_task.submit, submit),
        spacing=Space.MD,
    )
