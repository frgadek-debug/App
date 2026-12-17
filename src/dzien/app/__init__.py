"""App shell: startup, root state, routes and the bottom navigation."""

from __future__ import annotations

import logging

import flet as ft

from dzien.app.bootstrap import bootstrap
from dzien.app.fatal_error import FatalError
from dzien.app.root import App
from dzien.shared.theme import FONT_FILES

logger = logging.getLogger(__name__)


def main(page: ft.Page) -> None:
    page.title = "Dzień"
    page.fonts = FONT_FILES
    page.padding = 0
    try:
        boot = bootstrap()
    except Exception as error:
        logger.exception("Startup failed")
        page.render(FatalError, f"{type(error).__name__}: {error}")
        return
    page.render_views(App, boot)


__all__ = ["main"]
