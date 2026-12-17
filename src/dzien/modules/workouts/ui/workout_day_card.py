"""Trening card on the day view."""

from __future__ import annotations

from datetime import date

import flet as ft

from dzien.modules.workouts.data.workout_day_repository import planned_workouts_count
from dzien.shared.data import use_query
from dzien.shared.i18n import use_strings
from dzien.shared.navigation import Paths, use_navigator
from dzien.shared.theme import Space, TypeVariant, use_palette
from dzien.shared.ui import AppText, Card


@ft.component
def WorkoutDayCard(day: date) -> ft.Control:
    s = use_strings()
    palette = use_palette()
    nav = use_navigator()
    result = use_query(lambda db, user_id: planned_workouts_count(db, user_id, day), [day])
    count = result.data or 0
    summary = s.workout_card.planned.format(count=count) if count else s.workout_card.none
    return Card(
        ft.Column(
            [
                AppText(s.workout_card.title, TypeVariant.BODY_STRONG),
                ft.Row(
                    [
                        ft.Icon(ft.Icons.FITNESS_CENTER, size=18, color=palette.text_secondary),
                        AppText(summary, secondary=True, expand=True),
                    ],
                    spacing=Space.XS,
                ),
            ],
            spacing=Space.XS,
        ),
        on_click=lambda: nav.switch_tab(Paths.WORKOUTS),
    )
