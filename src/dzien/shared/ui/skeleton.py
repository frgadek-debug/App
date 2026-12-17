"""Placeholder blocks shown while something loads."""

from __future__ import annotations

import flet as ft

from dzien.shared.theme import Radius, use_palette


@ft.component
def Skeleton(height: int, *, width: int | None = None, radius: int = Radius.TILE) -> ft.Control:
    palette = use_palette()
    return ft.Container(height=height, width=width, bgcolor=palette.surface, border_radius=radius)
