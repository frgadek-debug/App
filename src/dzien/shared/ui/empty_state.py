"""Empty state: an icon, one sentence on what to do next and at most one button."""

from __future__ import annotations

from collections.abc import Callable

import flet as ft

from dzien.shared.theme import Space, TypeVariant, use_palette
from dzien.shared.ui.buttons import PrimaryButton
from dzien.shared.ui.pill import Badge
from dzien.shared.ui.text import AppText


@ft.component
def EmptyState(
    icon: ft.IconData,
    body: str,
    *,
    title: str | None = None,
    badge: str | None = None,
    action_label: str | None = None,
    on_action: Callable[[], None] | None = None,
) -> ft.Control:
    palette = use_palette()
    children: list[ft.Control] = [
        ft.Container(
            content=ft.Icon(icon, size=26, color=palette.text_primary),
            width=56,
            height=56,
            bgcolor=palette.surface,
            border_radius=28,
            alignment=ft.Alignment.CENTER,
        )
    ]
    if badge:
        children.append(Badge(badge))
    if title:
        children.append(AppText(title, TypeVariant.TITLE, align=ft.TextAlign.CENTER))
    children.append(AppText(body, secondary=True, align=ft.TextAlign.CENTER))
    if action_label and on_action:
        children.append(ft.Container(height=Space.XS))
        children.append(PrimaryButton(action_label, on_action, secondary=True))
    return ft.Container(
        content=ft.Column(
            children,
            spacing=Space.SM,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.Padding.symmetric(horizontal=Space.MD, vertical=Space.XL),
        alignment=ft.Alignment.CENTER,
    )
