"""Route paths and the navigator handed to components.

Modules navigate by path through `use_navigator()`, so they never import each other.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import date

import flet as ft

from dzien.shared.dates import to_key


class Paths:
    TODAY = "/"
    CALENDAR = "/calendar"
    WORKOUTS = "/workouts"
    NUTRITION = "/nutrition"
    PROFILE = "/profile"
    ONBOARDING = "/onboarding"
    SIGN_IN = "/sign-in"


def day_path(day: date) -> str:
    return f"{Paths.CALENDAR}/{to_key(day)}"


def add_task_path(day: date) -> str:
    return f"/add-task/{to_key(day)}"


@dataclass(frozen=True, slots=True)
class Navigator:
    go: Callable[[str], None]
    """Opens a screen on top of the current one (remembers where to go back)."""
    back: Callable[[], None]
    """Returns to the previous screen (or Today)."""
    replace: Callable[[str], None]
    """Shows another screen in place of the current one, without a back step."""
    switch_tab: Callable[[str], None]
    """Switches the bottom tab and forgets the back history."""


def _unavailable(_: str = "") -> None:
    raise RuntimeError("NavigationContext is not provided")


NavigationContext = ft.create_context(
    Navigator(go=_unavailable, back=_unavailable, replace=_unavailable, switch_tab=_unavailable)
)


def use_navigator() -> Navigator:
    return ft.use_context(NavigationContext)
