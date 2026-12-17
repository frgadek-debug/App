"""Screen layout: header (left action, title pill, right action), scrolling body and an
optional primary action pinned above the bottom navigation."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

import flet as ft

from dzien.shared.theme import TOUCH_TARGET, Space, use_palette
from dzien.shared.ui.buttons import IconAction
from dzien.shared.ui.pill import TitlePill


@dataclass(frozen=True, slots=True)
class HeaderAction:
    icon: ft.IconData
    label: str
    on_click: Callable[[], None]


@ft.component
def ScreenHeader(
    title: str, *, left: HeaderAction | None = None, right: HeaderAction | None = None
) -> ft.Control:
    def slot(action: HeaderAction | None) -> ft.Control:
        if action is None:
            return ft.Container(width=TOUCH_TARGET, height=TOUCH_TARGET)
        return IconAction(action.icon, action.on_click, label=action.label)

    return ft.Container(
        content=ft.Row(
            [
                slot(left),
                ft.Container(content=TitlePill(title), expand=True, alignment=ft.Alignment.CENTER),
                slot(right),
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.Padding.symmetric(horizontal=Space.XS, vertical=Space.XS),
    )


@ft.component
def Screen(
    header: ft.Control,
    body: list[ft.Control],
    *,
    bottom: ft.Control | None = None,
    spacing: int = Space.MD,
) -> ft.Control:
    palette = use_palette()
    children: list[ft.Control] = [
        header,
        ft.ListView(
            controls=body,
            expand=True,
            spacing=spacing,
            padding=ft.Padding.only(left=Space.MD, right=Space.MD, top=Space.XS, bottom=Space.XL),
        ),
    ]
    if bottom is not None:
        children.append(
            ft.Container(
                content=bottom,
                padding=ft.Padding.only(
                    left=Space.MD, right=Space.MD, bottom=Space.SM, top=Space.XS
                ),
            )
        )
    return ft.Container(
        content=ft.SafeArea(content=ft.Column(children, spacing=0, expand=True), expand=True),
        bgcolor=palette.background,
        expand=True,
    )
