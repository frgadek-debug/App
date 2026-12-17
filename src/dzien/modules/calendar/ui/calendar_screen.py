"""Kalendarz: week and month view. Tapping a day opens the same view as Today."""

from __future__ import annotations

from datetime import timedelta

import flet as ft

from dzien.modules.calendar.data import day_items_repository as repo
from dzien.modules.calendar.ui.month_grid import MonthGrid
from dzien.modules.calendar.ui.week_list import WeekList
from dzien.shared.data import use_query
from dzien.shared.dates import add_months, month_grid, start_of_week, today
from dzien.shared.hooks import use_value
from dzien.shared.i18n import formatting, use_strings
from dzien.shared.navigation import Paths, day_path, use_navigator
from dzien.shared.theme import Space, TypeVariant, use_palette
from dzien.shared.ui import AppText, HeaderAction, Screen, ScreenHeader, SegmentedControl

WEEK = "week"
MONTH = "month"


@ft.component
def CalendarScreen() -> ft.Control:
    s = use_strings()
    palette = use_palette()
    nav = use_navigator()
    current_day = today()
    mode, set_mode = use_value(MONTH)
    cursor, set_cursor = use_value(current_day)

    if mode == MONTH:
        grid = month_grid(cursor)
        start, end = grid[0][0], grid[-1][-1]
    else:
        start = start_of_week(cursor)
        end = start + timedelta(days=6)
    counts = use_query(
        lambda db, user_id: repo.count_by_date(db, user_id, start, end), [start, end]
    )

    def shift(step: int) -> None:
        if mode == MONTH:
            set_cursor(add_months(cursor, step))
        else:
            set_cursor(cursor + timedelta(days=7 * step))

    previous_label = s.calendar.previous_month if mode == MONTH else s.calendar.previous_week
    next_label = s.calendar.next_month if mode == MONTH else s.calendar.next_week
    navigator_row = ft.Row(
        [
            ft.IconButton(
                ft.Icons.CHEVRON_LEFT,
                icon_color=palette.text_primary,
                tooltip=previous_label,
                on_click=lambda _: shift(-1),
            ),
            ft.Container(
                content=AppText(formatting.month_title(s, cursor), TypeVariant.TITLE),
                expand=True,
                alignment=ft.Alignment.CENTER,
            ),
            ft.IconButton(
                ft.Icons.CHEVRON_RIGHT,
                icon_color=palette.text_primary,
                tooltip=next_label,
                on_click=lambda _: shift(1),
            ),
        ]
    )
    day_counts = counts.data or {}
    view = (
        MonthGrid(cursor, current_day, day_counts, lambda day: nav.go(day_path(day)))
        if mode == MONTH
        else WeekList(cursor, current_day, day_counts, lambda day: nav.go(day_path(day)))
    )
    return Screen(
        ScreenHeader(
            s.calendar.title,
            left=HeaderAction(
                ft.Icons.ACCOUNT_CIRCLE_OUTLINED, s.common.profile, lambda: nav.go(Paths.PROFILE)
            ),
            right=HeaderAction(
                ft.Icons.TODAY_OUTLINED, s.common.today, lambda: set_cursor(current_day)
            ),
        ),
        [
            SegmentedControl(
                [(WEEK, s.calendar.week), (MONTH, s.calendar.month)],
                mode,
                set_mode,
            ),
            ft.Container(height=Space.XXS),
            navigator_row,
            view,
        ],
        spacing=Space.XS,
    )
