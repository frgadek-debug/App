from collections.abc import Iterator

import pytest

from dzien.shared.db import LOCAL_USER_ID, Database, migrate


@pytest.fixture
def db() -> Iterator[Database]:
    database = Database.open(":memory:")
    migrate(database)
    yield database
    database.close()


@pytest.fixture
def user_id() -> str:
    return LOCAL_USER_ID
