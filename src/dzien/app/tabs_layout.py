"""Bottom navigation with up to 4 tabs. Disabled modules disappear from it."""

from __future__ import annotations

from dataclasses import dataclass

import flet as ft

from dzien.shared.i18n import use_strings
from dzien.shared.navigation import Paths, use_navigator
from dzien.shared.preferences import AppModule, use_preferences
from dzien.shared.theme import use_palette


@dataclass(frozen=True, slots=True)
class Tab:
    path: str
    label: str
    icon: ft.IconData
    selected_icon: ft.IconData
    module: AppModule | None = None


def active_tab_index(tabs: list[Tab], location: str) -> int:
    for index, tab in enumerate(tabs):
        if tab.path != Paths.TODAY and location.startswith(tab.path):
            return index
    return 0


@ft.component
def TabsLayout() -> ft.View:
    s = use_strings()
    palette = use_palette()
    nav = use_navigator()
    modules = use_preferences().value.enabled_modules
    location = ft.use_route_location()

    all_tabs = [
        Tab(Paths.TODAY, s.tabs.today, ft.Icons.HOME_OUTLINED, ft.Icons.HOME),
        Tab(
            Paths.CALENDAR,
            s.tabs.calendar,
            ft.Icons.CALENDAR_MONTH_OUTLINED,
            ft.Icons.CALENDAR_MONTH,
        ),
        Tab(
            Paths.WORKOUTS,
            s.tabs.workouts,
            ft.Icons.FITNESS_CENTER_OUTLINED,
            ft.Icons.FITNESS_CENTER,
            AppModule.WORKOUTS,
        ),
        Tab(
            Paths.NUTRITION,
            s.tabs.nutrition,
            ft.Icons.RESTAURANT_OUTLINED,
            ft.Icons.RESTAURANT,
            AppModule.NUTRITION,
        ),
    ]
    tabs = [tab for tab in all_tabs if tab.module is None or tab.module in modules]

    def on_change(e: ft.Event[ft.NavigationBar]) -> None:
        index = e.control.selected_index
        if 0 <= index < len(tabs):
            nav.switch_tab(tabs[index].path)

    return ft.View(
        route=ft.use_view_path(),
        padding=0,
        bgcolor=palette.background,
        controls=[ft.Container(content=ft.use_route_outlet(), expand=True)],
        navigation_bar=ft.NavigationBar(
            selected_index=active_tab_index(tabs, location),
            bgcolor=palette.background,
            indicator_color=palette.accent,
            border=ft.Border.only(top=ft.BorderSide(1, palette.border)),
            destinations=[
                ft.NavigationBarDestination(
                    label=tab.label,
                    icon=ft.Icon(tab.icon, color=palette.text_secondary),
                    selected_icon=ft.Icon(tab.selected_icon, color=palette.on_accent),
                )
                for tab in tabs
            ],
            on_change=on_change,
        ),
    )
