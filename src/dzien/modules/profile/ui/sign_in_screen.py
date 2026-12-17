"""Logowanie: e-mail and password, validated before calling Supabase."""

from __future__ import annotations

import flet as ft
from pydantic import ValidationError

from dzien.shared.auth import AuthError, AuthErrorKind, Credentials, use_auth
from dzien.shared.hooks import use_value
from dzien.shared.i18n import use_strings
from dzien.shared.navigation import use_navigator
from dzien.shared.tasks import run_async
from dzien.shared.theme import Space, TypeVariant
from dzien.shared.ui import (
    AppText,
    HeaderAction,
    LabeledField,
    PrimaryButton,
    Screen,
    ScreenHeader,
    show_toast,
)
from dzien.shared.validation import FieldError, field_errors, message_for


@ft.component
def SignInScreen() -> ft.Control:
    s = use_strings()
    auth = use_auth()
    nav = use_navigator()
    sign_up, set_sign_up = use_value(False)
    email, set_email = use_value("")
    password, set_password = use_value("")
    errors, set_errors = use_value(dict[str, FieldError]())
    busy, set_busy = use_value(False)

    def error_text(field: str) -> str | None:
        error = errors.get(field)
        return message_for(s, error) if error else None

    async def submit() -> None:
        try:
            credentials = Credentials(email=email, password=password)
        except ValidationError as error:
            set_errors(field_errors(error))
            return
        set_errors({})
        set_busy(True)
        try:
            if sign_up:
                signed_in = await auth.sign_up(credentials.email, credentials.password)
                show_toast(s.auth.signed_in if signed_in else s.auth.check_email)
            else:
                await auth.sign_in(credentials.email, credentials.password)
                show_toast(s.auth.signed_in)
            nav.back()
        except AuthError as error:
            message = (
                s.auth.invalid_credentials
                if error.kind is AuthErrorKind.INVALID_CREDENTIALS
                else s.auth.failed
            )
            show_toast(message, error=True)
        finally:
            set_busy(False)

    title = s.auth.sign_up_title if sign_up else s.auth.title
    body: list[ft.Control] = [AppText(s.auth.subtitle, secondary=True)]
    if not auth.configured:
        body.append(AppText(s.auth.not_configured, TypeVariant.BODY_STRONG))
        body.append(PrimaryButton(s.auth.continue_local, nav.back, secondary=True))
    else:
        body += [
            LabeledField(
                s.auth.email,
                email,
                set_email,
                error=error_text("email"),
                keyboard=ft.KeyboardType.EMAIL,
                autofocus=True,
            ),
            LabeledField(
                s.auth.password,
                password,
                set_password,
                error=error_text("password"),
                password=True,
                on_submit=lambda: run_async(submit),
            ),
            PrimaryButton(
                s.auth.submit_sign_up if sign_up else s.auth.submit_sign_in,
                lambda: run_async(submit),
                disabled=busy,
            ),
            ft.TextButton(
                content=AppText(
                    s.auth.to_sign_in if sign_up else s.auth.to_sign_up,
                    TypeVariant.CAPTION_STRONG,
                ),
                on_click=lambda _: set_sign_up(not sign_up),
            ),
            PrimaryButton(s.auth.continue_local, nav.back, secondary=True),
        ]
    return Screen(
        ScreenHeader(title, left=HeaderAction(ft.Icons.CLOSE, s.common.close, nav.back)),
        body,
        spacing=Space.MD,
    )
