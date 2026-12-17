"""Runs async handlers (network calls) from synchronous UI callbacks."""

from __future__ import annotations

from collections.abc import Callable, Coroutine
from typing import Any

import flet as ft


def run_async(handler: Callable[[], Coroutine[Any, Any, None]]) -> None:
    ft.context.page.run_task(handler)
