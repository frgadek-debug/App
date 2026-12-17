"""Maps our palette onto Flutter's Material theme, so built-in controls
(text fields, snack bars, the navigation bar) follow the same tokens."""

from __future__ import annotations

import flet as ft

from dzien.shared.theme.tokens import Font, Palette


def material_theme(palette: Palette) -> ft.Theme:
    p = palette
    return ft.Theme(
        use_material3=True,
        font_family=Font.REGULAR,
        scaffold_bgcolor=p.background,
        canvas_color=p.background,
        card_bgcolor=p.card,
        divider_color=p.border,
        splash_color=ft.Colors.with_opacity(0.08, p.text_primary),
        highlight_color=ft.Colors.with_opacity(0.04, p.text_primary),
        color_scheme=ft.ColorScheme(
            primary=p.accent,
            on_primary=p.on_accent,
            secondary=p.accent,
            on_secondary=p.on_accent,
            surface=p.background,
            on_surface=p.text_primary,
            on_surface_variant=p.text_secondary,
            surface_container=p.surface,
            surface_container_high=p.surface,
            surface_container_highest=p.surface_strong,
            outline=p.border,
            outline_variant=p.border,
            error=p.danger,
            on_error=p.background,
            inverse_surface=p.text_primary,
            on_inverse_surface=p.background,
        ),
        navigation_bar_theme=ft.NavigationBarTheme(
            bgcolor=p.background,
            indicator_color=p.accent,
            overlay_color=ft.Colors.with_opacity(0.06, p.text_primary),
            elevation=0,
            height=72,
        ),
        snackbar_theme=ft.SnackBarTheme(
            bgcolor=p.text_primary,
            content_text_style=ft.TextStyle(color=p.background, font_family=Font.MEDIUM, size=14),
            behavior=ft.SnackBarBehavior.FLOATING,
        ),
        progress_indicator_theme=ft.ProgressIndicatorTheme(
            color=p.accent,
            circular_track_color=p.border,
            linear_track_color=p.border,
        ),
        page_transitions=ft.PageTransitionsTheme(
            android=ft.PageTransitionTheme.PREDICTIVE,
        ),
    )
