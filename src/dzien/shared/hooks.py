"""Typed wrappers around Flet hooks.

Flet's `use_state` setter also accepts an untyped updater function, which strict type
checking reports as partially unknown. `use_value` exposes a plain typed setter instead.
"""

from __future__ import annotations

from collections.abc import Callable

import flet as ft


def use_value[T](initial: T) -> tuple[T, Callable[[T], None]]:
    value, setter = ft.use_state(initial)  # pyright: ignore[reportUnknownVariableType, reportUnknownMemberType]

    def set_value(new_value: T) -> None:
        setter(new_value)

    return value, set_value
