"""Wygląd: theme, style variant and language, applied immediately."""

from __future__ import annotations

from dataclasses import replace

import flet as ft

from dzien.shared.i18n import use_strings
from dzien.shared.preferences import ColorSchemePreference, Language, use_preferences
from dzien.shared.theme import Space, StyleVariant, TypeVariant
from dzien.shared.ui import AppText, Card, SegmentedControl


@ft.component
def AppearanceSettings() -> ft.Control:
    s = use_strings()
    store = use_preferences()
    prefs = store.value

    def label(text: str) -> ft.Control:
        return AppText(text, TypeVariant.CAPTION_STRONG, secondary=True)

    return Card(
        ft.Column(
            [
                AppText(s.profile.appearance, TypeVariant.BODY_STRONG),
                label(s.profile.theme),
                SegmentedControl(
                    [
                        (ColorSchemePreference.DARK, s.profile.theme_dark),
                        (ColorSchemePreference.LIGHT, s.profile.theme_light),
                        (ColorSchemePreference.SYSTEM, s.profile.theme_system),
                    ],
                    prefs.color_scheme,
                    lambda v: store.update(replace(prefs, color_scheme=ColorSchemePreference(v))),
                ),
                label(s.profile.style),
                SegmentedControl(
                    [
                        (StyleVariant.MONO, s.profile.style_mono),
                        (StyleVariant.VIVID, s.profile.style_vivid),
                    ],
                    prefs.style_variant,
                    lambda v: store.update(replace(prefs, style_variant=StyleVariant(v))),
                ),
                AppText(s.profile.style_hint, TypeVariant.CAPTION, secondary=True),
                label(s.profile.language),
                SegmentedControl(
                    [(Language.PL, "Polski"), (Language.EN, "English")],
                    prefs.language,
                    lambda v: store.update(replace(prefs, language=Language(v))),
                ),
            ],
            spacing=Space.SM,
        )
    )
