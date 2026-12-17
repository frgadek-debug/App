"""Nawyki on the day view: habits scheduled for the day, ticked off with one tap."""

from __future__ import annotations

from datetime import date

import flet as ft

from dzien.modules.habits.data import habits_repository as repo
from dzien.modules.habits.domain.habit import HabitForDay
from dzien.modules.habits.ui.habit_tile import HabitTile
from dzien.shared.data import use_mutation, use_query
from dzien.shared.i18n import use_strings
from dzien.shared.theme import Space
from dzien.shared.ui import AppText, Card, EmptyState, SectionTitle


@ft.component
def HabitsDaySection(day: date) -> ft.Control:
    s = use_strings()
    result = use_query(lambda db, user_id: repo.list_for_day(db, user_id, day), [day])
    mutate = use_mutation()
    items = result.data or []

    def toggle(item: HabitForDay) -> None:
        mutate(
            lambda db, user_id: repo.set_done(db, user_id, item.habit.id, day, not item.done), None
        )

    if result.error is not None:
        body: ft.Control = Card(AppText(s.errors.load_failed, secondary=True))
    elif not items:
        body = Card(EmptyState(ft.Icons.REPEAT, s.habits_section.empty, badge=s.common.soon))
    else:
        rows: list[ft.Control] = [
            ft.Row([HabitTile(item, lambda item=item: toggle(item)) for item in items[i : i + 2]])
            for i in range(0, len(items), 2)
        ]
        body = ft.Column(rows, spacing=Space.XS)

    done = sum(1 for item in items if item.done)
    trailing = s.habits_section.done_count.format(done=done, total=len(items)) if items else None
    return ft.Column(
        [SectionTitle(s.habits_section.title, trailing=trailing), body], spacing=Space.SM
    )
