"""Any calendar day, opened from the calendar: the same view as Today."""

from __future__ import annotations

from datetime import date

import flet as ft

from dzien.modules.dashboard.ui.day_view import DayView
from dzien.shared.i18n import use_strings
from dzien.shared.navigation import day_path, use_navigator
from dzien.shared.ui import HeaderAction, ScreenHeader


@ft.component
def DayScreen(day: date) -> ft.Control:
    s = use_strings()
    nav = use_navigator()
    return DayView(
        day,
        ScreenHeader(
            s.calendar.day_title,
            left=HeaderAction(ft.Icons.ARROW_BACK, s.common.back, nav.back),
        ),
        lambda other: nav.replace(day_path(other)),
        show_greeting=False,
    )
