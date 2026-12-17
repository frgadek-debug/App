"""Plan dnia: the items of one day, ticked off with one tap."""

from __future__ import annotations

from datetime import date

import flet as ft

from dzien.modules.calendar.data import day_items_repository as repo
from dzien.modules.calendar.domain.day_item import DayItem, DayItemStatus
from dzien.modules.calendar.ui.labels import type_label
from dzien.shared.data import use_mutation, use_query
from dzien.shared.dates import format_time_of_day
from dzien.shared.i18n import use_strings
from dzien.shared.theme import Space, use_palette
from dzien.shared.ui import AppText, Card, ListRow, RoundCheckbox, Skeleton


@ft.component
def DayTimeline(day: date) -> ft.Control:
    s = use_strings()
    palette = use_palette()
    result = use_query(lambda db, user_id: repo.list_day_items(db, user_id, day), [day])
    mutate = use_mutation()

    if result.error is not None:
        return Card(AppText(s.errors.load_failed, secondary=True))
    if result.data is None:
        return Skeleton(120, radius=20)
    if not result.data:
        return Card(AppText(s.today.timeline_empty, secondary=True))

    def toggle(item: DayItem) -> None:
        status = DayItemStatus.PLANNED if item.is_done else DayItemStatus.DONE
        mutate(lambda db, user_id: repo.set_status(db, user_id, item.id, status), None)

    rows: list[ft.Control] = []
    for index, item in enumerate(result.data):
        if index:
            rows.append(ft.Divider(height=1, thickness=1, color=palette.border))
        rows.append(
            ListRow(
                format_time_of_day(item.start_time) if item.start_time else "–",
                item.title,
                type_label(s, item.type),
                muted=item.is_done,
                trailing=RoundCheckbox(
                    item.is_done,
                    lambda item=item: toggle(item),
                    label=s.today.mark_planned if item.is_done else s.today.mark_done,
                ),
            )
        )
    return Card(ft.Column(rows, spacing=Space.XXS), padding=Space.SM)
