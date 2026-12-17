"""Trening tab. Plans, set logging and progression arrive in stage 4."""

from __future__ import annotations

import flet as ft

from dzien.shared.i18n import use_strings
from dzien.shared.navigation import Paths, use_navigator
from dzien.shared.ui import EmptyState, HeaderAction, Screen, ScreenHeader


@ft.component
def WorkoutsScreen() -> ft.Control:
    s = use_strings()
    nav = use_navigator()
    return Screen(
        ScreenHeader(
            s.workouts.title,
            left=HeaderAction(
                ft.Icons.ACCOUNT_CIRCLE_OUTLINED, s.common.profile, lambda: nav.go(Paths.PROFILE)
            ),
        ),
        [
            ft.Container(height=48),
            EmptyState(
                ft.Icons.FITNESS_CENTER,
                s.workouts.empty_body,
                title=s.workouts.empty_title,
                badge=s.common.soon,
            ),
        ],
    )
