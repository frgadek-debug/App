from datetime import UTC, date, datetime, time

import pytest

from dzien.shared import dates


def test_key_round_trip():
    assert dates.to_key(date(2026, 12, 7)) == "2026-12-07"
    assert dates.parse_key("2026-12-07") == date(2026, 12, 7)


@pytest.mark.parametrize("value", ["2026-02-30", "2026-1-01", "", "20261207", 20261207])
def test_is_date_key_rejects_invalid(value: object):
    assert not dates.is_date_key(value)


def test_week_starts_on_monday():
    sunday = date(2026, 12, 20)
    assert dates.start_of_week(sunday) == date(2026, 12, 14)
    week = dates.week_days(sunday)
    assert len(week) == 7
    assert week[0].isoweekday() == 1
    assert week[-1] == sunday


def test_add_months_wraps_years():
    assert dates.add_months(date(2026, 12, 31), 1) == date(2027, 1, 1)
    assert dates.add_months(date(2026, 1, 15), -1) == date(2025, 12, 1)


def test_month_grid_covers_whole_month_in_full_weeks():
    grid = dates.month_grid(date(2026, 12, 17))
    assert grid[0][0] == date(2026, 11, 30)  # Monday before 1 December
    assert grid[-1][-1] == date(2027, 1, 3)
    assert all(len(week) == 7 for week in grid)
    days_in_month = [d for week in grid for d in week if d.month == 12]
    assert len(days_in_month) == 31


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("07:30", time(7, 30)),
        (" 23:59 ", time(23, 59)),
        ("24:00", None),
        ("7:30", None),
        ("", None),
    ],
)
def test_parse_time_of_day(text: str, expected: time | None):
    assert dates.parse_time_of_day(text) == expected


def test_now_iso_is_utc_with_z_suffix():
    moment = datetime(2026, 12, 17, 6, 0, 0, tzinfo=UTC)
    assert dates.now_iso(moment) == "2026-12-17T06:00:00.000Z"


@pytest.mark.parametrize(
    ("hour", "period"),
    [(6, dates.DayPeriod.MORNING), (12, dates.DayPeriod.AFTERNOON), (18, dates.DayPeriod.EVENING)],
)
def test_day_period(hour: int, period: dates.DayPeriod):
    assert dates.day_period(datetime(2026, 12, 17, hour)) is period
