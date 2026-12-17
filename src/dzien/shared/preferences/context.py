"""Preferences for components: `use_preferences()` returns the value and an updater."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

import flet as ft

from dzien.shared.preferences.models import Preferences


@dataclass(frozen=True, slots=True)
class PreferencesStore:
    value: Preferences
    update: Callable[[Preferences], None]
    """Saves the new preferences and re-renders the app (theme, language)."""


def _not_provided(_: Preferences) -> None:
    raise RuntimeError("PreferencesContext is not provided")


PreferencesContext = ft.create_context(PreferencesStore(Preferences(), _not_provided))


def use_preferences() -> PreferencesStore:
    return ft.use_context(PreferencesContext)
