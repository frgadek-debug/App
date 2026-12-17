"""Week strip: 7 day chips, the selected day filled with the accent color."""

from __future__ import annotations

from collections.abc import Callable
from datetime import date

import flet as ft

from dzien.shared.dates import week_days
from dzien.shared.i18n import formatting, use_strings
from dzien.shared.theme import Font, Radius, use_palette


@ft.component
def WeekStrip(selected: date, today: date, on_select: Callable[[date], None]) -> ft.Control:
    palette = use_palette()
    s = use_strings()

    def chip(day: date) -> ft.Control:
        active = day == selected
        is_today = day == today
        text_color = palette.on_accent if active else palette.text_primary
        return ft.Semantics(
            button=True,
            selected=active,
            label=formatting.day_long(s, day),
            expand=True,
            content=ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            formatting.weekday_short(s, day),
                            size=12,
                            font_family=Font.MEDIUM,
                            color=palette.on_accent if active else palette.text_secondary,
                        ),
                        ft.Text(
                            str(day.day),
                            size=16,
                            font_family=Font.MONO_BOLD if is_today or active else Font.MONO_MEDIUM,
                            color=text_color,
                        ),
                    ],
                    spacing=4,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                height=64,
                bgcolor=palette.accent if active else None,
                border=ft.Border.all(1, palette.border) if is_today and not active else None,
                border_radius=Radius.PILL,
                animate=ft.Animation(150, ft.AnimationCurve.EASE_OUT),
                on_click=lambda _: on_select(day),
            ),
        )

    return ft.Row([chip(day) for day in week_days(selected)], spacing=4)
