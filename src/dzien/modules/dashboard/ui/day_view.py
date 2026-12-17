"""The day view shared by Today and any calendar day: one timeline, all modules."""

from __future__ import annotations

from collections.abc import Callable
from datetime import date

import flet as ft

from dzien.modules.calendar import DayTimeline
from dzien.modules.habits import HabitsDaySection
from dzien.modules.nutrition import NutritionDayCard
from dzien.modules.workouts import WorkoutDayCard
from dzien.shared.dates import day_period, today
from dzien.shared.i18n import formatting, use_strings
from dzien.shared.navigation import add_task_path, use_navigator
from dzien.shared.preferences import AppModule, use_preferences
from dzien.shared.theme import Space, TypeVariant
from dzien.shared.ui import AppText, PrimaryButton, Screen, SectionTitle, WeekStrip


@ft.component
def DayView(
    day: date,
    header: ft.Control,
    on_select_day: Callable[[date], None],
    *,
    show_greeting: bool,
) -> ft.Control:
    s = use_strings()
    nav = use_navigator()
    modules = use_preferences().value.enabled_modules

    title = formatting.greeting(s, day_period()) if show_greeting else formatting.day_long(s, day)
    sections: list[ft.Control] = [
        ft.Column(
            [
                AppText(title, TypeVariant.DISPLAY),
                AppText(formatting.day_long(s, day), secondary=True)
                if show_greeting
                else ft.Container(),
            ],
            spacing=2,
        ),
        WeekStrip(day, today(), on_select_day),
    ]
    if AppModule.NUTRITION in modules:
        sections.append(NutritionDayCard(day))
    if AppModule.WORKOUTS in modules:
        sections.append(WorkoutDayCard(day))
    if AppModule.HABITS in modules:
        sections.append(HabitsDaySection(day))
    sections += [SectionTitle(s.today.timeline_title), DayTimeline(day)]

    return Screen(
        header,
        sections,
        bottom=PrimaryButton(s.common.add, lambda: nav.go(add_task_path(day)), icon=ft.Icons.ADD),
        spacing=Space.MD,
    )
