"""Card: 1 px border, 20 px radius, no shadow. A clickable card ends with a chevron."""

from __future__ import annotations

from collections.abc import Callable

import flet as ft

from dzien.shared.theme import BORDER_WIDTH, Radius, Space, use_palette


@ft.component
def Card(
    content: ft.Control,
    *,
    on_click: Callable[[], None] | None = None,
    padding: int = Space.MD,
    semantics_label: str | None = None,
) -> ft.Control:
    palette = use_palette()
    body: ft.Control = content
    if on_click is not None:
        body = ft.Row(
            [
                ft.Container(content=content, expand=True),
                ft.Icon(ft.Icons.CHEVRON_RIGHT, size=20, color=palette.text_secondary),
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )
    container = ft.Container(
        content=body,
        padding=padding,
        bgcolor=palette.card,
        border=ft.Border.all(BORDER_WIDTH, palette.border),
        border_radius=Radius.CARD,
        ink=on_click is not None,
        on_click=(lambda _: on_click()) if on_click is not None else None,
    )
    if semantics_label:
        return ft.Semantics(content=container, label=semantics_label, button=on_click is not None)
    return container
