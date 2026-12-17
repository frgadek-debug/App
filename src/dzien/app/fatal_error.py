"""Shown when the app cannot start (for example the database cannot be opened)."""

from __future__ import annotations

import flet as ft

from dzien.shared.i18n import use_strings
from dzien.shared.theme import Space, TypeVariant
from dzien.shared.ui import AppText


@ft.component
def FatalError(details: str) -> ft.Control:
    s = use_strings()
    return ft.SafeArea(
        content=ft.Container(
            content=ft.Column(
                [
                    ft.Icon(ft.Icons.ERROR_OUTLINE, size=32),
                    AppText(s.errors.database_title, TypeVariant.TITLE),
                    AppText(s.errors.database_body, secondary=True),
                    ft.Text(details, selectable=True, size=12),
                ],
                spacing=Space.SM,
            ),
            padding=Space.LG,
        )
    )
