"""Habit tile: icon, name and state; one tap ticks it off."""

from __future__ import annotations

from collections.abc import Callable

import flet as ft

from dzien.modules.habits.domain.habit import HabitForDay
from dzien.shared.theme import BORDER_WIDTH, Radius, Space, TypeVariant, use_palette
from dzien.shared.ui import AppText


@ft.component
def HabitTile(item: HabitForDay, on_toggle: Callable[[], None]) -> ft.Control:
    palette = use_palette()
    done = item.done
    return ft.Semantics(
        button=True,
        checked=done,
        label=item.habit.name,
        expand=True,
        content=ft.Container(
            content=ft.Row(
                [
                    ft.Icon(ft.Icons.REPEAT, size=20, color=palette.text_primary),
                    AppText(item.habit.name, TypeVariant.BODY_STRONG, max_lines=2, expand=True),
                    ft.Container(
                        content=ft.Icon(ft.Icons.CHECK, size=14, color=palette.on_accent)
                        if done
                        else None,
                        width=22,
                        height=22,
                        border_radius=11,
                        bgcolor=palette.success if done else None,
                        border=None if done else ft.Border.all(1.5, palette.text_secondary),
                        alignment=ft.Alignment.CENTER,
                    ),
                ],
                spacing=Space.XS,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=Space.SM,
            border=ft.Border.all(BORDER_WIDTH, palette.border),
            border_radius=Radius.TILE,
            bgcolor=palette.card,
            ink=True,
            on_click=lambda _: on_toggle(),
        ),
    )
