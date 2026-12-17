"""Round checkbox used in list rows (min. 44 px touch target)."""

from __future__ import annotations

from collections.abc import Callable

import flet as ft

from dzien.shared.theme import TOUCH_TARGET, use_palette


@ft.component
def RoundCheckbox(checked: bool, on_toggle: Callable[[], None], *, label: str) -> ft.Control:
    palette = use_palette()
    return ft.Semantics(
        checked=checked,
        button=True,
        label=label,
        content=ft.Container(
            content=ft.Container(
                content=ft.Icon(ft.Icons.CHECK, size=16, color=palette.on_accent)
                if checked
                else None,
                width=26,
                height=26,
                border_radius=13,
                bgcolor=palette.accent if checked else None,
                border=None if checked else ft.Border.all(1.5, palette.text_secondary),
                alignment=ft.Alignment.CENTER,
                animate=ft.Animation(150, ft.AnimationCurve.EASE_OUT),
            ),
            width=TOUCH_TARGET,
            height=TOUCH_TARGET,
            alignment=ft.Alignment.CENTER,
            border_radius=TOUCH_TARGET // 2,
            on_click=lambda _: on_toggle(),
        ),
    )
