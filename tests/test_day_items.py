from datetime import date, time

import pytest
from pydantic import ValidationError

from dzien.modules.calendar.data import day_items_repository as repo
from dzien.modules.calendar.domain.day_item import DayItemStatus, DayItemType, NewTask
from dzien.modules.calendar.domain.task_form import TASK_TITLE_MAX_LENGTH, TaskForm
from dzien.shared.db import Database
from dzien.shared.validation import ValidationCode, field_errors

DAY = date(2026, 12, 17)


def test_lists_timed_items_first_then_any_time_in_creation_order(db: Database, user_id: str):
    repo.create_task(db, user_id, DAY, NewTask("Bez godziny 1", None))
    repo.create_task(db, user_id, DAY, NewTask("Wieczorem", time(18, 30)))
    repo.create_task(db, user_id, DAY, NewTask("Rano", time(7, 0)))
    repo.create_task(db, user_id, DAY, NewTask("Bez godziny 2", None))
    titles = [item.title for item in repo.list_day_items(db, user_id, DAY)]
    assert titles == ["Rano", "Wieczorem", "Bez godziny 1", "Bez godziny 2"]


def test_items_are_scoped_to_user_and_day(db: Database, user_id: str):
    repo.create_task(db, user_id, DAY, NewTask("Moje", None))
    repo.create_task(db, "someone-else", DAY, NewTask("Cudze", None))
    repo.create_task(db, user_id, date(2026, 12, 18), NewTask("Jutro", None))
    items = repo.list_day_items(db, user_id, DAY)
    assert [item.title for item in items] == ["Moje"]
    assert items[0].type is DayItemType.TASK


def test_set_status_marks_done_and_back(db: Database, user_id: str):
    item_id = repo.create_task(db, user_id, DAY, NewTask("Zakupy", None))
    repo.set_status(db, user_id, item_id, DayItemStatus.DONE)
    assert repo.list_day_items(db, user_id, DAY)[0].is_done
    completed = db.query_one("SELECT completed_at FROM day_items WHERE id = ?", (item_id,))
    assert completed is not None and completed["completed_at"] is not None
    repo.set_status(db, user_id, item_id, DayItemStatus.PLANNED)
    assert not repo.list_day_items(db, user_id, DAY)[0].is_done


def test_count_by_date_skips_deleted(db: Database, user_id: str):
    repo.create_task(db, user_id, DAY, NewTask("A", None))
    deleted = repo.create_task(db, user_id, DAY, NewTask("B", None))
    repo.create_task(db, user_id, date(2026, 12, 20), NewTask("C", None))
    db.execute("UPDATE day_items SET deleted_at = '2026-12-17T10:00:00Z' WHERE id = ?", (deleted,))
    counts = repo.count_by_date(db, user_id, date(2026, 12, 14), date(2026, 12, 20))
    assert counts == {DAY: 1, date(2026, 12, 20): 1}


def test_task_form_trims_and_parses_time():
    task = TaskForm(title="  Zakupy  ", time=" 07:05 ").to_new_task()
    assert task == NewTask("Zakupy", time(7, 5))
    assert TaskForm(title="Bez godziny").to_new_task().start_time is None


@pytest.mark.parametrize(
    ("title", "time_text", "field", "code"),
    [
        ("   ", "", "title", ValidationCode.REQUIRED),
        ("x" * (TASK_TITLE_MAX_LENGTH + 1), "", "title", ValidationCode.MAX_LENGTH),
        ("Zakupy", "25:00", "time", ValidationCode.TIME),
    ],
)
def test_task_form_errors(title: str, time_text: str, field: str, code: ValidationCode):
    with pytest.raises(ValidationError) as caught:
        TaskForm(title=title, time=time_text)
    errors = field_errors(caught.value)
    assert errors[field].code is code
