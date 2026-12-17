import pytest

from dzien.shared.theme import (
    PALETTES,
    Brightness,
    ColorSchemePreference,
    Palette,
    resolve_brightness,
)

ALL_PALETTES = [palette for variants in PALETTES.values() for palette in variants.values()]


def _luminance(hex_color: str) -> float:
    channels = [int(hex_color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def _contrast(a: str, b: str) -> float:
    la, lb = sorted((_luminance(a), _luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


@pytest.mark.parametrize("palette", ALL_PALETTES)
def test_text_contrast_meets_wcag_aa(palette: Palette):
    for surface in (palette.background, palette.card):
        assert _contrast(palette.text_primary, surface) >= 7
        assert _contrast(palette.text_secondary, surface) >= 4.5
    assert _contrast(palette.on_accent, palette.accent) >= 4.5


def test_system_scheme_follows_phone():
    import flet as ft

    assert resolve_brightness(ColorSchemePreference.SYSTEM, ft.Brightness.LIGHT) is Brightness.LIGHT
    assert resolve_brightness(ColorSchemePreference.SYSTEM, None) is Brightness.DARK
    assert resolve_brightness(ColorSchemePreference.LIGHT, ft.Brightness.DARK) is Brightness.LIGHT
