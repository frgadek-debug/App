"""Section heading with an optional trailing caption."""

from __future__ import annotations

import flet as ft

from dzien.shared.theme import Space, TypeVariant
from dzien.shared.ui.text import AppText


@ft.component
def SectionTitle(title: str, *, trailing: str | None = None) -> ft.Control:
    children: list[ft.Control] = [AppText(title, TypeVariant.TITLE, expand=True)]
    if trailing:
        children.append(AppText(trailing, TypeVariant.CAPTION, secondary=True))
    return ft.Container(
        content=ft.Row(children, vertical_alignment=ft.CrossAxisAlignment.END),
        padding=ft.Padding.only(top=Space.XS),
    )
