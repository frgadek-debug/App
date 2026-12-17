"""Text in the app's type scale."""

from __future__ import annotations

import flet as ft

from dzien.shared.theme import TYPE_SCALE, TypeVariant, use_palette


@ft.component
def AppText(
    value: str,
    variant: TypeVariant = TypeVariant.BODY,
    *,
    secondary: bool = False,
    color: str | None = None,
    align: ft.TextAlign = ft.TextAlign.START,
    max_lines: int | None = None,
    expand: bool = False,
) -> ft.Control:
    palette = use_palette()
    style = TYPE_SCALE[variant]
    return ft.Text(
        value,
        font_family=style.font_family,
        size=style.size,
        color=color or (palette.text_secondary if secondary else palette.text_primary),
        style=ft.TextStyle(height=style.line_height / style.size),
        text_align=align,
        max_lines=max_lines,
        overflow=ft.TextOverflow.ELLIPSIS if max_lines else ft.TextOverflow.CLIP,
        expand=expand,
    )
