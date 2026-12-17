"""App-wide services handed to components through a context."""

from __future__ import annotations

from dataclasses import dataclass
from typing import cast

import flet as ft

from dzien.shared.db import Database


@dataclass(frozen=True, slots=True)
class AppServices:
    db: Database
    user_id: str
    """Owner of new records. Stays "local" until account sync moves the data (later stage)."""


ServicesContext = ft.create_context(cast("AppServices | None", None))


def use_services() -> AppServices:
    services = ft.use_context(ServicesContext)
    if services is None:
        raise RuntimeError("ServicesContext is not provided")
    return services
