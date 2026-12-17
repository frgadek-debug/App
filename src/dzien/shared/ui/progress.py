"""Progress: a ring (calories) and a horizontal bar, accent on a grey track."""

from __future__ import annotations

import flet as ft

from dzien.shared.theme import Radius, use_palette


@ft.component
def ProgressRing(value: float, center: ft.Control, *, size: int = 120) -> ft.Control:
    palette = use_palette()
    return ft.Stack(
        [
            ft.ProgressRing(
                value=max(0.0, min(value, 1.0)),
                width=size,
                height=size,
                stroke_width=10,
                color=palette.accent,
                bgcolor=palette.border,
                stroke_cap=ft.StrokeCap.ROUND,
            ),
            ft.Container(content=center, width=size, height=size, alignment=ft.Alignment.CENTER),
        ],
        width=size,
        height=size,
    )


@ft.component
def ProgressBar(value: float, *, color: str | None = None) -> ft.Control:
    palette = use_palette()
    return ft.ProgressBar(
        value=max(0.0, min(value, 1.0)),
        color=color or palette.accent,
        bgcolor=palette.border,
        bar_height=6,
        border_radius=Radius.PILL,
    )
