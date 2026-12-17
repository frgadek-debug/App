"""Week view: one row per day with the number of planned items."""

from __future__ import annotations

from collections.abc import Callable
from datetime import date

import flet as ft

from dzien.shared.dates import week_days
from dzien.shared.i18n import formatting, use_strings
from dzien.shared.theme import BORDER_WIDTH, Font, Radius, Space, TypeVariant, use_palette
from dzien.shared.ui import AppText


@ft.component
def WeekList(
    week_of: date, today: date, counts: dict[date, int], on_open: Callable[[date], None]
) -> ft.Control:
    palette = use_palette()
    s = use_strings()

    def row(day: date) -> ft.Control:
        count = counts.get(day, 0)
        is_today = day == today
        return ft.Container(
            content=ft.Row(
                [
                    ft.Container(
                        content=ft.Text(
                            str(day.day),
                            font_family=Font.MONO_BOLD,
                            size=16,
                            color=palette.on_accent if is_today else palette.text_primary,
                        ),
                        width=40,
                        height=40,
                        border_radius=20,
                        bgcolor=palette.accent if is_today else palette.surface,
                        alignment=ft.Alignment.CENTER,
                    ),
                    ft.Column(
                        [
                            AppText(formatting.day_long(s, day), TypeVariant.BODY_STRONG),
                            AppText(
                                s.calendar.items_count.format(count=count)
                                if count
                                else s.calendar.day_empty,
                                TypeVariant.CAPTION,
                                secondary=True,
                            ),
                        ],
                        spacing=2,
                        expand=True,
                    ),
                    ft.Icon(ft.Icons.CHEVRON_RIGHT, size=20, color=palette.text_secondary),
                ],
                spacing=Space.SM,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=ft.Padding.symmetric(horizontal=Space.SM, vertical=Space.SM),
            border=ft.Border.all(BORDER_WIDTH, palette.border),
            border_radius=Radius.TILE,
            bgcolor=palette.card,
            ink=True,
            on_click=lambda _: on_open(day),
        )

    return ft.Column([row(day) for day in week_days(week_of)], spacing=Space.XS)
