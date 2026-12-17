"""List row: time or number on the left, title with a caption, trailing control."""

from __future__ import annotations

import flet as ft

from dzien.shared.theme import Font, Space, TypeVariant, use_palette
from dzien.shared.ui.text import AppText


@ft.component
def ListRow(
    leading: str,
    title: str,
    subtitle: str | None = None,
    *,
    trailing: ft.Control | None = None,
    muted: bool = False,
) -> ft.Control:
    palette = use_palette()
    texts: list[ft.Control] = [
        AppText(title, TypeVariant.BODY_STRONG, secondary=muted, max_lines=2),
    ]
    if subtitle:
        texts.append(AppText(subtitle, TypeVariant.CAPTION, secondary=True))
    row: list[ft.Control] = [
        ft.Container(
            content=ft.Text(
                leading, font_family=Font.MONO_MEDIUM, size=15, color=palette.text_secondary
            ),
            width=56,
        ),
        ft.Column(texts, spacing=2, expand=True),
    ]
    if trailing is not None:
        row.append(trailing)
    return ft.Container(
        content=ft.Row(row, vertical_alignment=ft.CrossAxisAlignment.CENTER, spacing=Space.XS),
        padding=ft.Padding.symmetric(vertical=Space.XXS),
    )
