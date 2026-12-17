"""App settings and onboarding answers (Preferencje in the concept document)."""

# ColorSchemePreference lives with the theme tokens; it is re-exported from this package.

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from dzien.shared.theme.tokens import ColorSchemePreference, StyleVariant


class Language(StrEnum):
    PL = "pl"
    EN = "en"


class UnitSystem(StrEnum):
    METRIC = "metric"
    IMPERIAL = "imperial"


class AppModule(StrEnum):
    """Modules the user can switch off ("bez liczenia kalorii")."""

    WORKOUTS = "workouts"
    NUTRITION = "nutrition"
    HABITS = "habits"


ALL_MODULES: tuple[AppModule, ...] = tuple(AppModule)


@dataclass(frozen=True, slots=True)
class Preferences:
    language: Language = Language.PL
    color_scheme: ColorSchemePreference = ColorSchemePreference.DARK
    style_variant: StyleVariant = StyleVariant.MONO
    unit_system: UnitSystem = UnitSystem.METRIC
    time_zone: str = "UTC"
    enabled_modules: tuple[AppModule, ...] = field(default=ALL_MODULES)
    onboarding_completed_at: str | None = None
