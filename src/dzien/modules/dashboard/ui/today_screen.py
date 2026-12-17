"""Dziś: the center of the app. The week strip switches days in place."""

from __future__ import annotations

import flet as ft

from dzien.modules.dashboard.ui.day_view import DayView
from dzien.shared.dates import today
from dzien.shared.hooks import use_value
from dzien.shared.i18n import use_strings
from dzien.shared.navigation import Paths, use_navigator
from dzien.shared.ui import HeaderAction, ScreenHeader


@ft.component
def TodayScreen() -> ft.Control:
    s = use_strings()
    nav = use_navigator()
    selected, set_selected = use_value(today())
    return DayView(
        selected,
        ScreenHeader(
            s.tabs.today,
            left=HeaderAction(
                ft.Icons.ACCOUNT_CIRCLE_OUTLINED, s.common.profile, lambda: nav.go(Paths.PROFILE)
            ),
            right=HeaderAction(
                ft.Icons.CALENDAR_MONTH_OUTLINED,
                s.today.open_calendar,
                lambda: nav.switch_tab(Paths.CALENDAR),
            ),
        ),
        set_selected,
        show_greeting=selected == today(),
    )
