"""Columns shared by every synced record.

- `id`: random UUID, so records created offline never collide
- `user_id`: owner ("local" until the user signs in and the data is moved to the account)
- `created_at` / `updated_at`: ISO 8601 UTC, used for sync conflict resolution
- `deleted_at`: soft-delete marker, so deletions also sync between devices
"""

from __future__ import annotations

import uuid
from typing import TypedDict

from dzien.shared.dates import now_iso

LOCAL_USER_ID = "local"


class NewRecordFields(TypedDict):
    id: str
    user_id: str
    created_at: str
    updated_at: str


def new_id() -> str:
    return str(uuid.uuid4())


def new_record_fields(user_id: str) -> NewRecordFields:
    timestamp = now_iso()
    return {"id": new_id(), "user_id": user_id, "created_at": timestamp, "updated_at": timestamp}
