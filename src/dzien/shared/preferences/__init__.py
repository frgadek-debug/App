"""App settings (language, theme, style, units, enabled modules)."""

from dzien.shared.preferences import repository
from dzien.shared.preferences.context import (
    PreferencesContext,
    PreferencesStore,
    use_preferences,
)
from dzien.shared.preferences.models import (
    ALL_MODULES,
    AppModule,
    ColorSchemePreference,
    Language,
    Preferences,
    UnitSystem,
)

__all__ = [
    "ALL_MODULES",
    "AppModule",
    "ColorSchemePreference",
    "Language",
    "Preferences",
    "PreferencesContext",
    "PreferencesStore",
    "UnitSystem",
    "repository",
    "use_preferences",
]
