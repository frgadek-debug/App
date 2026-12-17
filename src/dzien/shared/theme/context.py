"""Active palette for components: `use_palette()`."""

from __future__ import annotations

import flet as ft

from dzien.shared.theme.tokens import (
    Brightness,
    ColorSchemePreference,
    Palette,
    StyleVariant,
    palette_for,
)

DEFAULT_PALETTE = palette_for(StyleVariant.MONO, Brightness.DARK)

PaletteContext = ft.create_context(DEFAULT_PALETTE)


def use_palette() -> Palette:
    return ft.use_context(PaletteContext)


def resolve_brightness(
    preference: ColorSchemePreference, platform_brightness: ft.Brightness | None
) -> Brightness:
    if preference is ColorSchemePreference.DARK:
        return Brightness.DARK
    if preference is ColorSchemePreference.LIGHT:
        return Brightness.LIGHT
    return Brightness.LIGHT if platform_brightness == ft.Brightness.LIGHT else Brightness.DARK


def resolve_palette(
    variant: StyleVariant,
    preference: ColorSchemePreference,
    platform_brightness: ft.Brightness | None,
) -> Palette:
    return palette_for(variant, resolve_brightness(preference, platform_brightness))
