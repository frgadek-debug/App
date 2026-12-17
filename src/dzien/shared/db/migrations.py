"""Schema migrations, tracked with SQLite's `PRAGMA user_version`.

Append new migrations to MIGRATIONS; never edit one that has shipped.
"""

from __future__ import annotations

from dataclasses import dataclass

from dzien.shared.db.database import Database
from dzien.shared.db.schema_v1 import SCHEMA_V1


@dataclass(frozen=True, slots=True)
class Migration:
    version: int
    description: str
    sql: str


MIGRATIONS: tuple[Migration, ...] = (Migration(1, "initial schema", SCHEMA_V1),)

LATEST_VERSION = MIGRATIONS[-1].version


class MigrationError(RuntimeError):
    """The database is newer than this app or a migration failed."""


def migrate(db: Database) -> int:
    """Brings the database to LATEST_VERSION. Returns the number of migrations applied."""
    current = db.user_version()
    if current > LATEST_VERSION:
        raise MigrationError(
            f"Database version {current} is newer than the app supports ({LATEST_VERSION})."
        )
    pending = [m for m in MIGRATIONS if m.version > current]
    for migration in pending:
        # executescript() commits on its own, so the whole migration and the version bump
        # go into one explicit transaction inside the script.
        try:
            db.execute_script(
                f"BEGIN;\n{migration.sql}\nPRAGMA user_version = {migration.version};\nCOMMIT;"
            )
        except Exception as error:
            if db.in_transaction:
                db.execute("ROLLBACK")
            raise MigrationError(f"Migration {migration.version} failed: {error}") from error
    return len(pending)
