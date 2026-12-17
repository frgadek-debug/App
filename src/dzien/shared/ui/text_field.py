"""Labelled text field with an inline, translated error message."""

from __future__ import annotations

from collections.abc import Callable

import flet as ft

from dzien.shared.theme import Font, Radius, Space, TypeVariant, use_palette
from dzien.shared.ui.text import AppText


@ft.component
def LabeledField(
    label: str,
    value: str,
    on_change: Callable[[str], None],
    *,
    hint: str | None = None,
    error: str | None = None,
    password: bool = False,
    keyboard: ft.KeyboardType = ft.KeyboardType.TEXT,
    max_length: int | None = None,
    autofocus: bool = False,
    on_submit: Callable[[], None] | None = None,
) -> ft.Control:
    palette = use_palette()
    return ft.Column(
        [
            AppText(label, TypeVariant.CAPTION_STRONG, secondary=True),
            ft.TextField(
                value=value,
                hint_text=hint,
                error=error,
                password=password,
                can_reveal_password=password,
                keyboard_type=keyboard,
                max_length=max_length,
                counter="",
                autofocus=autofocus,
                filled=True,
                bgcolor=palette.surface,
                fill_color=palette.surface,
                border_radius=Radius.FIELD,
                border_color=palette.danger if error else palette.surface,
                focused_border_color=palette.danger if error else palette.text_primary,
                border_width=1,
                text_style=ft.TextStyle(
                    font_family=Font.REGULAR, size=15, color=palette.text_primary
                ),
                hint_style=ft.TextStyle(
                    font_family=Font.REGULAR, size=15, color=palette.text_secondary
                ),
                error_style=ft.TextStyle(font_family=Font.MEDIUM, size=13, color=palette.danger),
                content_padding=ft.Padding.symmetric(horizontal=Space.MD, vertical=Space.SM),
                cursor_color=palette.text_primary,
                on_change=lambda e: on_change(e.control.value),
                on_submit=(lambda _: on_submit()) if on_submit else None,
            ),
        ],
        spacing=Space.XS,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )
