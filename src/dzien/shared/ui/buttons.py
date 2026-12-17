"""Buttons: pill shaped, at least 44 px high."""

from __future__ import annotations

from collections.abc import Callable

import flet as ft

from dzien.shared.theme import TOUCH_TARGET, Font, Radius, Space, use_palette


@ft.component
def PrimaryButton(
    label: str,
    on_click: Callable[[], None],
    *,
    icon: ft.IconData | None = None,
    disabled: bool = False,
    secondary: bool = False,
) -> ft.Control:
    """Full-width pill. `secondary` swaps the accent fill for the surface color."""
    palette = use_palette()
    background = palette.surface if secondary else palette.accent
    foreground = palette.text_primary if secondary else palette.on_accent
    children: list[ft.Control] = []
    if icon is not None:
        children.append(ft.Icon(icon, size=20, color=foreground))
    children.append(ft.Text(label, font_family=Font.SEMIBOLD, size=15, color=foreground))
    return ft.Semantics(
        button=True,
        label=label,
        content=ft.Container(
            content=ft.Row(children, alignment=ft.MainAxisAlignment.CENTER, spacing=Space.XS),
            height=52,
            bgcolor=background,
            border=ft.Border.all(1, palette.border) if secondary else None,
            border_radius=Radius.PILL,
            opacity=0.4 if disabled else 1.0,
            ink=not disabled,
            on_click=None if disabled else (lambda _: on_click()),
        ),
    )


@ft.component
def IconAction(icon: ft.IconData, on_click: Callable[[], None], *, label: str) -> ft.Control:
    """Round icon button with a 44 px touch target and an accessibility label."""
    palette = use_palette()
    return ft.IconButton(
        icon=icon,
        icon_color=palette.text_primary,
        icon_size=24,
        width=TOUCH_TARGET,
        height=TOUCH_TARGET,
        tooltip=label,
        on_click=lambda _: on_click(),
    )
