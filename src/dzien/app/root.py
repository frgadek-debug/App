"""Root component: holds app-wide state and provides it to every screen."""

from __future__ import annotations

from typing import cast

import flet as ft

from dzien.app.bootstrap import Bootstrap
from dzien.app.routes import NotFound, build_routes
from dzien.shared.auth import AuthContext, AuthSession, AuthState
from dzien.shared.data import DataRevision, DataRevisionContext
from dzien.shared.hooks import use_value
from dzien.shared.i18n import StringsContext, strings_for
from dzien.shared.navigation import NavigationContext, Navigator
from dzien.shared.preferences import Preferences, PreferencesContext, PreferencesStore, repository
from dzien.shared.services import ServicesContext
from dzien.shared.theme import Brightness, PaletteContext, material_theme, resolve_palette

_MAX_HISTORY = 20


@ft.component
def App(boot: Bootstrap) -> list[ft.View]:
    page = ft.context.page
    services = boot.services
    preferences, set_preferences = use_value(boot.preferences)
    revision, set_revision = use_value(0)
    platform_brightness, set_platform_brightness = use_value(page.platform_brightness)
    session, set_session = use_value(cast("AuthSession | None", None))
    history = ft.use_memo(lambda: list[str](), [])  # same list for the app's lifetime

    palette = resolve_palette(
        preferences.style_variant, preferences.color_scheme, platform_brightness
    )
    strings = strings_for(preferences.language)

    def apply_theme() -> None:
        theme = material_theme(palette)
        page.theme = theme
        page.dark_theme = theme
        page.theme_mode = (
            ft.ThemeMode.DARK if palette.brightness is Brightness.DARK else ft.ThemeMode.LIGHT
        )
        page.bgcolor = palette.background
        page.update()

    ft.use_effect(apply_theme, [palette])

    def listen_to_platform_brightness() -> None:
        def on_change(_: ft.PlatformBrightnessChangeEvent) -> None:
            set_platform_brightness(page.platform_brightness)

        page.on_platform_brightness_change = on_change

    ft.use_effect(listen_to_platform_brightness, [])

    def update_preferences(value: Preferences) -> None:
        repository.save(services.db, services.user_id, value)
        set_preferences(value)

    # --- navigation -----------------------------------------------------------------
    def go(path: str) -> None:
        history.append(page.route or "/")
        del history[:-_MAX_HISTORY]
        page.navigate(path)

    def back() -> None:
        page.navigate(history.pop() if history else "/")

    def switch_tab(path: str) -> None:
        history.clear()
        page.navigate(path)

    navigator = Navigator(go=go, back=back, replace=page.navigate, switch_tab=switch_tab)

    # --- account --------------------------------------------------------------------
    client = boot.auth_client

    async def sign_in(email: str, password: str) -> None:
        assert client is not None
        set_session(await client.sign_in(email, password))

    async def sign_up(email: str, password: str) -> bool:
        assert client is not None
        new_session = await client.sign_up(email, password)
        set_session(new_session)
        return new_session is not None

    async def sign_out() -> None:
        if client is not None and session is not None:
            await client.sign_out(session)
        set_session(None)

    auth = AuthState(
        configured=client is not None,
        session=session,
        sign_in=sign_in,
        sign_up=sign_up,
        sign_out=sign_out,
    )

    def router() -> list[ft.View]:
        return ft.Router(build_routes(), not_found=NotFound, manage_views=True)  # pyright: ignore[reportReturnType, reportUnknownMemberType]

    return ServicesContext(
        services,
        lambda: PreferencesContext(
            PreferencesStore(preferences, update_preferences),
            lambda: PaletteContext(
                palette,
                lambda: StringsContext(
                    strings,
                    lambda: DataRevisionContext(
                        DataRevision(revision, lambda: set_revision(revision + 1)),
                        lambda: AuthContext(auth, lambda: NavigationContext(navigator, router)),
                    ),
                ),
            ),
        ),
    )
