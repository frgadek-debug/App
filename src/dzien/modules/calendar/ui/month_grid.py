"""Month view: Monday-first grid, today highlighted, a dot under days with items."""

from __future__ import annotations

from collections.abc import Callable
from datetime import date

import flet as ft

from dzien.shared.dates import is_same_month, month_grid
from dzien.shared.i18n import formatting, use_strings
from dzien.shared.theme import TOUCH_TARGET, Font, Space, use_palette


@ft.component
def MonthGrid(
    month: date,
    today: date,
    counts: dict[date, int],
    on_open: Callable[[date], None],
) -> ft.Control:
    palette = use_palette()
    s = use_strings()

    def cell(day: date) -> ft.Control:
        in_month = is_same_month(day, month)
        is_today = day == today
        has_items = counts.get(day, 0) > 0
        number_color = (
            palette.on_accent
            if is_today
            else (palette.text_primary if in_month else palette.text_secondary)
        )
        return ft.Semantics(
            button=True,
            label=formatting.day_long(s, day),
            expand=True,
            content=ft.Container(
                content=ft.Column(
                    [
                        ft.Container(
                            content=ft.Text(
                                str(day.day),
                                font_family=Font.MONO_BOLD if is_today else Font.MONO_MEDIUM,
                                size=15,
                                color=number_color,
                                opacity=1.0 if in_month else 0.45,
                            ),
                            width=40,
                            height=40,
                            border_radius=20,
                            bgcolor=palette.accent if is_today else None,
                            alignment=ft.Alignment.CENTER,
                        ),
                        ft.Container(
                            width=5,
                            height=5,
                            border_radius=3,
                            bgcolor=palette.text_primary if has_items else None,
                        ),
                    ],
                    spacing=3,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                height=TOUCH_TARGET + 12,
                alignment=ft.Alignment.CENTER,
                on_click=lambda _: on_open(day),
            ),
        )

    weekday_row = ft.Row(
        [
            ft.Text(
                label,
                expand=True,
                text_align=ft.TextAlign.CENTER,
                size=13,
                font_family=Font.MEDIUM,
                color=palette.text_secondary,
            )
            for label in s.date.weekdays_short
        ]
    )
    weeks = [ft.Row([cell(day) for day in week]) for week in month_grid(month)]
    return ft.Column([weekday_row, *weeks], spacing=Space.XXS)
