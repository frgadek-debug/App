"""Profil: appearance, personalization and account."""

from __future__ import annotations

import flet as ft

from dzien import APP_VERSION
from dzien.modules.profile.ui.account_settings import AccountSettings
from dzien.modules.profile.ui.appearance_settings import AppearanceSettings
from dzien.shared.i18n import use_strings
from dzien.shared.navigation import Paths, use_navigator
from dzien.shared.theme import Space, TypeVariant
from dzien.shared.ui import AppText, Card, HeaderAction, PrimaryButton, Screen, ScreenHeader


@ft.component
def ProfileScreen() -> ft.Control:
    s = use_strings()
    nav = use_navigator()
    return Screen(
        ScreenHeader(s.profile.title, left=HeaderAction(ft.Icons.CLOSE, s.common.close, nav.back)),
        [
            AppearanceSettings(),
            Card(
                ft.Column(
                    [
                        AppText(s.profile.personalization, TypeVariant.BODY_STRONG),
                        PrimaryButton(
                            s.profile.open_onboarding,
                            lambda: nav.go(Paths.ONBOARDING),
                            icon=ft.Icons.TRACK_CHANGES,
                            secondary=True,
                        ),
                    ],
                    spacing=Space.SM,
                )
            ),
            AccountSettings(),
            AppText(
                s.profile.version.format(version=APP_VERSION),
                TypeVariant.CAPTION,
                secondary=True,
                align=ft.TextAlign.CENTER,
            ),
        ],
    )
