"""Short confirmation or error message at the bottom of the screen."""

from __future__ import annotations

import flet as ft


def show_toast(message: str, *, error: bool = False) -> None:
    page = ft.context.page
    icon = ft.Icons.ERROR_OUTLINE if error else ft.Icons.CHECK_CIRCLE_OUTLINE
    page.show_dialog(
        ft.SnackBar(
            content=ft.Row([ft.Icon(icon, size=18), ft.Text(message, expand=True)], spacing=8),
            duration=ft.Duration(seconds=3),
            show_close_icon=error,
        )
    )
