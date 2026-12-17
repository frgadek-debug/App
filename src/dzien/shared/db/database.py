"""Thin, typed wrapper around a local SQLite connection.

The app is local-first: every read and write goes to SQLite on the phone. Queries are
small and fast, so they run synchronously on the UI event loop.
"""

from __future__ import annotations

import os
import sqlite3
from collections.abc import Generator, Sequence
from contextlib import contextmanager
from pathlib import Path

type SqlValue = str | int | float | bytes | None
type SqlParams = Sequence[SqlValue]

DATABASE_FILE_NAME = "dzien.sqlite3"


def default_database_path() -> Path:
    """Where the database lives.

    `DZIEN_DB_PATH` overrides it (tests, screenshots). Packaged Flet apps get a private
    data directory in `FLET_APP_STORAGE_DATA`; during development we fall back to
    `~/.dzien`.
    """
    override = os.environ.get("DZIEN_DB_PATH")
    if override:
        return Path(override)
    data_dir = os.environ.get("FLET_APP_STORAGE_DATA")
    base = Path(data_dir) if data_dir else Path.home() / ".dzien"
    return base / DATABASE_FILE_NAME


class Database:
    """One SQLite connection with explicit transactions."""

    def __init__(self, connection: sqlite3.Connection) -> None:
        self._connection = connection
        self._connection.row_factory = sqlite3.Row

    @classmethod
    def open(cls, path: Path | str) -> Database:
        """Opens (and creates) the database. Pass ":memory:" for an in-memory one."""
        if isinstance(path, Path):
            path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(str(path), isolation_level=None, check_same_thread=False)
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute("PRAGMA journal_mode = WAL")
        return cls(connection)

    def query(self, sql: str, params: SqlParams = ()) -> list[sqlite3.Row]:
        return list(self._connection.execute(sql, params))

    def query_one(self, sql: str, params: SqlParams = ()) -> sqlite3.Row | None:
        row: sqlite3.Row | None = self._connection.execute(sql, params).fetchone()
        return row

    def scalar_int(self, sql: str, params: SqlParams = ()) -> int:
        row = self.query_one(sql, params)
        return 0 if row is None or row[0] is None else int(row[0])

    def execute(self, sql: str, params: SqlParams = ()) -> int:
        """Runs one statement (autocommit unless inside `transaction()`). Returns rowcount."""
        return self._connection.execute(sql, params).rowcount

    def execute_script(self, script: str) -> None:
        self._connection.executescript(script)

    @contextmanager
    def transaction(self) -> Generator[None]:
        """Groups statements; rolls everything back if the block raises."""
        self._connection.execute("BEGIN")
        try:
            yield
        except BaseException:
            self._connection.execute("ROLLBACK")
            raise
        self._connection.execute("COMMIT")

    @property
    def in_transaction(self) -> bool:
        return self._connection.in_transaction

    def user_version(self) -> int:
        return self.scalar_int("PRAGMA user_version")

    def close(self) -> None:
        self._connection.close()
