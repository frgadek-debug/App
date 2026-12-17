"""Segmented control: the active option is an accent pill, the others stay grey."""

from __future__ import annotations

from collections.abc import Callable, Sequence

import flet as ft

from dzien.shared.theme import Font, Radius, Space, use_palette


@ft.component
def SegmentedControl(
    options: Sequence[tuple[str, str]],
    value: str,
    on_change: Callable[[str], None],
) -> ft.Control:
    """`options` are (value, label) pairs."""
    palette = use_palette()

    def segment(option_value: str, label: str) -> ft.Control:
        active = option_value == value
        return ft.Semantics(
            button=True,
            selected=active,
            label=label,
            expand=True,
            content=ft.Container(
                content=ft.Text(
                    label,
                    font_family=Font.SEMIBOLD if active else Font.MEDIUM,
                    size=14,
                    color=palette.on_accent if active else palette.text_secondary,
                    text_align=ft.TextAlign.CENTER,
                ),
                alignment=ft.Alignment.CENTER,
                height=40,
                bgcolor=palette.accent if active else None,
                border_radius=Radius.PILL,
                animate=ft.Animation(150, ft.AnimationCurve.EASE_OUT),
                on_click=lambda _: on_change(option_value),
            ),
        )

    return ft.Container(
        content=ft.Row([segment(v, label) for v, label in options], spacing=Space.XXS),
        bgcolor=palette.surface,
        border_radius=Radius.PILL,
        padding=Space.XXS,
    )
