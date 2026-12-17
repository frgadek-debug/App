"""Design tokens: the only source of colors, spacing, radii, type and motion values.

Two style variants live side by side until the final look is chosen:
- `mono`:  monochrome and sporty (concept document): black/white pills, 1 px borders
- `vivid`: dark with colorful accents (reference screenshots): violet accent
Each has a light and a dark palette. Default: dark + mono.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class StyleVariant(StrEnum):
    MONO = "mono"
    VIVID = "vivid"


class Brightness(StrEnum):
    LIGHT = "light"
    DARK = "dark"


class ColorSchemePreference(StrEnum):
    """The user's theme choice; SYSTEM follows the phone setting."""

    DARK = "dark"
    LIGHT = "light"
    SYSTEM = "system"


@dataclass(frozen=True, slots=True)
class MacroColors:
    kcal: str
    protein: str
    fat: str
    carbs: str
    fiber: str


@dataclass(frozen=True, slots=True)
class Palette:
    brightness: Brightness
    background: str
    """Screen background."""
    card: str
    """Card background (cards always also have a 1 px border)."""
    surface: str
    """Inactive pills, inputs, tile backgrounds."""
    surface_strong: str
    """Pressed or raised surface."""
    border: str
    """Card borders, list separators, progress tracks."""
    text_primary: str
    text_secondary: str
    accent: str
    """Primary buttons, active states, charts."""
    on_accent: str
    """Text and icons placed on `accent`."""
    danger: str
    """Errors and warnings only, always paired with an icon and text."""
    success: str
    """Completion state (done habit, finished set)."""
    macro: MacroColors


PALETTES: dict[StyleVariant, dict[Brightness, Palette]] = {
    StyleVariant.MONO: {
        Brightness.DARK: Palette(
            brightness=Brightness.DARK,
            background="#0A0A0A",
            card="#0A0A0A",
            surface="#18181B",
            surface_strong="#27272A",
            border="#27272A",
            text_primary="#FAFAFA",
            text_secondary="#A1A1AA",
            accent="#FAFAFA",
            on_accent="#0A0A0A",
            danger="#F87171",
            success="#FAFAFA",
            macro=MacroColors("#FAFAFA", "#E4E4E7", "#A1A1AA", "#71717A", "#52525B"),
        ),
        Brightness.LIGHT: Palette(
            brightness=Brightness.LIGHT,
            background="#FFFFFF",
            card="#FFFFFF",
            surface="#F4F4F5",
            surface_strong="#E4E4E7",
            border="#E4E4E7",
            text_primary="#0A0A0A",
            text_secondary="#71717A",
            accent="#0A0A0A",
            on_accent="#FAFAFA",
            danger="#DC2626",
            success="#0A0A0A",
            macro=MacroColors("#0A0A0A", "#27272A", "#52525B", "#71717A", "#A1A1AA"),
        ),
    },
    StyleVariant.VIVID: {
        Brightness.DARK: Palette(
            brightness=Brightness.DARK,
            background="#09090B",
            card="#141418",
            surface="#1C1C21",
            surface_strong="#2A2A31",
            border="#2A2A31",
            text_primary="#FAFAFA",
            text_secondary="#A1A1AA",
            accent="#6D5DF5",
            on_accent="#FFFFFF",
            danger="#F87171",
            success="#4ADE80",
            macro=MacroColors("#F0ABFC", "#7DD3FC", "#FDE68A", "#A78BFA", "#86EFAC"),
        ),
        Brightness.LIGHT: Palette(
            brightness=Brightness.LIGHT,
            background="#FFFFFF",
            card="#FFFFFF",
            surface="#F4F4F5",
            surface_strong="#E4E4E7",
            border="#E4E4E7",
            text_primary="#0A0A0A",
            text_secondary="#71717A",
            accent="#6D5DF5",
            on_accent="#FFFFFF",
            danger="#DC2626",
            success="#16A34A",
            macro=MacroColors("#C026D3", "#0284C7", "#CA8A04", "#7C3AED", "#16A34A"),
        ),
    },
}


class Space:
    """Spacing scale: 4 / 8 / 12 / 16 / 20 / 24 / 32 px."""

    XXS = 4
    XS = 8
    SM = 12
    MD = 16
    LG = 20
    XL = 24
    XXL = 32


class Radius:
    FIELD = 12
    TILE = 16
    CARD = 20
    PILL = 999


BORDER_WIDTH = 1
TOUCH_TARGET = 44
"""Minimum touch target in px (Material and HIG)."""


class Font:
    """Font family names registered in `fonts.py` (one family per weight)."""

    REGULAR = "Geist"
    MEDIUM = "GeistMedium"
    SEMIBOLD = "GeistSemiBold"
    BOLD = "GeistBold"
    MONO_MEDIUM = "GeistMonoMedium"
    MONO_BOLD = "GeistMonoBold"


@dataclass(frozen=True, slots=True)
class TypeStyle:
    size: int
    line_height: int
    font_family: str


class TypeVariant(StrEnum):
    DISPLAY = "display"
    TITLE = "title"
    BODY = "body"
    BODY_STRONG = "body_strong"
    CAPTION = "caption"
    CAPTION_STRONG = "caption_strong"
    NUMBER = "number"
    NUMBER_SMALL = "number_small"


TYPE_SCALE: dict[TypeVariant, TypeStyle] = {
    TypeVariant.DISPLAY: TypeStyle(28, 34, Font.BOLD),  # greeting and screen titles
    TypeVariant.TITLE: TypeStyle(20, 26, Font.SEMIBOLD),  # section headings
    TypeVariant.BODY: TypeStyle(15, 21, Font.REGULAR),
    TypeVariant.BODY_STRONG: TypeStyle(15, 21, Font.SEMIBOLD),
    TypeVariant.CAPTION: TypeStyle(13, 18, Font.REGULAR),
    TypeVariant.CAPTION_STRONG: TypeStyle(13, 18, Font.SEMIBOLD),
    TypeVariant.NUMBER: TypeStyle(40, 46, Font.MONO_BOLD),  # big numbers, fixed-width digits
    TypeVariant.NUMBER_SMALL: TypeStyle(17, 22, Font.MONO_MEDIUM),
}


class Motion:
    """Animation durations in ms (150 to 250 ms, only where something changes)."""

    FAST = 150
    BASE = 200
    SLOW = 250


def palette_for(variant: StyleVariant, brightness: Brightness) -> Palette:
    return PALETTES[variant][brightness]
