"""Small pills: the screen title pill and neutral badges."""

from __future__ import annotations

import flet as ft

from dzien.shared.theme import Font, Radius, Space, use_palette


@ft.component
def TitlePill(label: str) -> ft.Control:
    palette = use_palette()
    return ft.Container(
        content=ft.Text(label, font_family=Font.SEMIBOLD, size=14, color=palette.on_accent),
        bgcolor=palette.accent,
        border_radius=Radius.PILL,
        padding=ft.Padding.symmetric(horizontal=Space.MD, vertical=Space.XS),
    )


@ft.component
def Badge(label: str) -> ft.Control:
    palette = use_palette()
    return ft.Container(
        content=ft.Text(label, font_family=Font.MEDIUM, size=12, color=palette.text_secondary),
        border=ft.Border.all(1, palette.border),
        border_radius=Radius.PILL,
        padding=ft.Padding.symmetric(horizontal=Space.XS + 2, vertical=Space.XXS),
    )
