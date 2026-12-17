"""Jedzenie tab. Product search, scanner and water arrive in stage 5."""

from __future__ import annotations

import flet as ft

from dzien.shared.i18n import use_strings
from dzien.shared.navigation import Paths, use_navigator
from dzien.shared.ui import EmptyState, HeaderAction, Screen, ScreenHeader


@ft.component
def NutritionScreen() -> ft.Control:
    s = use_strings()
    nav = use_navigator()
    return Screen(
        ScreenHeader(
            s.nutrition.title,
            left=HeaderAction(
                ft.Icons.ACCOUNT_CIRCLE_OUTLINED, s.common.profile, lambda: nav.go(Paths.PROFILE)
            ),
        ),
        [
            ft.Container(height=48),
            EmptyState(
                ft.Icons.RESTAURANT,
                s.nutrition.empty_body,
                title=s.nutrition.empty_title,
                badge=s.common.soon,
            ),
        ],
    )
