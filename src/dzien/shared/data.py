"""Data loading and saving for components.

`use_query` reads from the local database and re-runs whenever its dependencies or the
global data revision change. `use_mutation` writes, bumps the revision so every screen
refreshes, and reports the outcome in a toast.
"""

from __future__ import annotations

import logging
from collections.abc import Callable, Sequence
from dataclasses import dataclass

import flet as ft

from dzien.shared.db import Database
from dzien.shared.i18n import use_strings
from dzien.shared.services import use_services
from dzien.shared.ui.toast import show_toast

logger = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class DataRevision:
    value: int
    bump: Callable[[], None]


DataRevisionContext = ft.create_context(DataRevision(0, lambda: None))


def use_data_revision() -> DataRevision:
    return ft.use_context(DataRevisionContext)


@dataclass(frozen=True, slots=True)
class QueryResult[T]:
    data: T | None
    error: Exception | None = None


type Loader[T] = Callable[[Database, str], T]
type Action = Callable[[Database, str], object]


def use_query[T](load: Loader[T], dependencies: Sequence[object]) -> QueryResult[T]:
    services = use_services()
    revision = use_data_revision().value

    def run() -> QueryResult[T]:
        try:
            return QueryResult(load(services.db, services.user_id))
        except Exception as error:
            logger.exception("Query failed")
            return QueryResult(None, error)

    return ft.use_memo(run, [*dependencies, revision])


def use_mutation() -> Callable[[Action, str | None], bool]:
    """Returns `run(action, success_message)`; `run` returns True when the save worked."""
    services = use_services()
    revision = use_data_revision()
    s = use_strings()

    def run(action: Action, success_message: str | None) -> bool:
        try:
            action(services.db, services.user_id)
        except Exception:
            logger.exception("Mutation failed")
            show_toast(s.errors.save_failed, error=True)
            return False
        revision.bump()
        if success_message:
            show_toast(success_message)
        return True

    return run
