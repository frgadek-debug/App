"""Route table. Route components are thin adapters: they read URL parameters and pick a
module screen. Tabs share one layout (bottom navigation); modals slide up on top."""

from __future__ import annotations

from datetime import date

import flet as ft

from dzien.app.tabs_layout import TabsLayout
from dzien.modules.calendar import AddTaskScreen, CalendarScreen
from dzien.modules.dashboard import DayScreen, TodayScreen
from dzien.modules.nutrition import NutritionScreen
from dzien.modules.profile import OnboardingScreen, ProfileScreen, SignInScreen
from dzien.modules.workouts import WorkoutsScreen
from dzien.shared.dates import parse_key
from dzien.shared.i18n import use_strings
from dzien.shared.navigation import Paths, use_navigator
from dzien.shared.theme import Space, TypeVariant, use_palette
from dzien.shared.ui import AppText, PrimaryButton


def _date_param() -> date | None:
    try:
        return parse_key(ft.use_route_params().get("date", ""))
    except ValueError:
        return None


@ft.component
def NotFound() -> ft.Control:
    s = use_strings()
    nav = use_navigator()
    return ft.Container(
        content=ft.Column(
            [
                AppText(s.not_found.title, TypeVariant.TITLE),
                PrimaryButton(s.not_found.back, lambda: nav.switch_tab(Paths.TODAY)),
            ],
            spacing=Space.MD,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        padding=Space.LG,
        expand=True,
        alignment=ft.Alignment.CENTER,
    )


@ft.component
def DayRoute() -> ft.Control:
    day = _date_param()
    return DayScreen(day) if day else NotFound()


def _modal(content: ft.Control) -> ft.View:
    palette = use_palette()
    return ft.View(
        route=ft.use_view_path(),
        fullscreen_dialog=True,
        padding=0,
        bgcolor=palette.background,
        controls=[ft.Container(content=content, expand=True)],
    )


@ft.component
def AddTaskRoute() -> ft.View:
    day = _date_param()
    return _modal(AddTaskScreen(day) if day else NotFound())


@ft.component
def ProfileRoute() -> ft.View:
    return _modal(ProfileScreen())


@ft.component
def OnboardingRoute() -> ft.View:
    return _modal(OnboardingScreen())


@ft.component
def SignInRoute() -> ft.View:
    return _modal(SignInScreen())


def build_routes() -> list[ft.Route]:
    return [
        ft.Route(
            path="/",
            component=TabsLayout,
            outlet=True,
            children=[
                ft.Route(index=True, component=TodayScreen),
                ft.Route(
                    path="calendar",
                    component=CalendarScreen,
                    children=[ft.Route(path=":date", component=DayRoute)],
                ),
                ft.Route(path="workouts", component=WorkoutsScreen),
                ft.Route(path="nutrition", component=NutritionScreen),
            ],
        ),
        ft.Route(path="add-task/:date", component=AddTaskRoute, modal=True),
        ft.Route(path="profile", component=ProfileRoute, modal=True),
        ft.Route(path="onboarding", component=OnboardingRoute, modal=True),
        ft.Route(path="sign-in", component=SignInRoute, modal=True),
    ]
