"""Konto: local mode, sign-in state and sign-out."""

from __future__ import annotations

import flet as ft

from dzien.shared.auth import use_auth
from dzien.shared.i18n import use_strings
from dzien.shared.navigation import Paths, use_navigator
from dzien.shared.tasks import run_async
from dzien.shared.theme import Space, TypeVariant
from dzien.shared.ui import AppText, Card, PrimaryButton, show_toast


@ft.component
def AccountSettings() -> ft.Control:
    s = use_strings()
    auth = use_auth()
    nav = use_navigator()

    async def sign_out() -> None:
        await auth.sign_out()
        show_toast(s.auth.signed_out)

    children: list[ft.Control] = [AppText(s.profile.account, TypeVariant.BODY_STRONG)]
    if not auth.configured:
        children.append(AppText(s.auth.not_configured, secondary=True))
    elif auth.session is None:
        children.append(AppText(s.profile.local_mode, secondary=True))
        children.append(
            PrimaryButton(s.profile.sign_in, lambda: nav.go(Paths.SIGN_IN), secondary=True)
        )
    else:
        children.append(
            AppText(s.profile.signed_in_as.format(email=auth.session.email), secondary=True)
        )
        children.append(
            PrimaryButton(
                s.profile.sign_out,
                lambda: run_async(sign_out),
                secondary=True,
            )
        )
    return Card(ft.Column(children, spacing=Space.SM))
