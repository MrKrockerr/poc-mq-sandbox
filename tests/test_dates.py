import datetime as dt
import doctest

import pytest

from sandboxapp import dates
from sandboxapp.dates import (
    add_business_days,
    business_days_between,
    humanize_duration,
    iso_week,
    parse_duration,
)


def test_dates_doctests():
    results = doctest.testmod(dates, verbose=False)
    assert results.failed == 0


@pytest.mark.parametrize(
    "text,seconds",
    [
        ("1h", 3600),
        ("1h30m", 5400),
        ("45s", 45),
        ("2m5s", 125),
        ("1d", 86400),
        ("1w", 604800),
        ("2w3d", 1468800),
        ("1w2d3h4m5s", 788645),
    ],
)
def test_parse_duration(text, seconds):
    assert parse_duration(text) == seconds


@pytest.mark.parametrize("text", ["", "1x", "h1", "-1h", "1h-30m", "abc", " 1h", "1y"])
def test_parse_duration_invalid_raises(text):
    with pytest.raises(ValueError):
        parse_duration(text)


def test_business_days_full_week():
    # Monday 14 Dec 2026 to Monday 21 Dec 2026
    assert business_days_between(dt.date(2026, 12, 14), dt.date(2026, 12, 21)) == 5


def test_business_days_weekend_only():
    assert business_days_between(dt.date(2026, 12, 19), dt.date(2026, 12, 21)) == 0


def test_business_days_empty_range():
    assert business_days_between(dt.date(2026, 12, 14), dt.date(2026, 12, 14)) == 0


def test_business_days_excludes_holidays():
    assert (
        business_days_between(
            dt.date(2026, 12, 14),
            dt.date(2026, 12, 21),
            holidays=[dt.date(2026, 12, 16)],
        )
        == 4
    )


def test_business_days_holiday_on_weekend_has_no_effect():
    assert (
        business_days_between(
            dt.date(2026, 12, 14),
            dt.date(2026, 12, 21),
            holidays=[dt.date(2026, 12, 19)],
        )
        == 5
    )


def test_business_days_no_holidays_defaults_to_none():
    assert business_days_between(dt.date(2026, 12, 14), dt.date(2026, 12, 21), holidays=None) == 5


def test_iso_week():
    assert iso_week(dt.date(2026, 12, 14)) == (2026, 51)


def test_iso_week_year_end_boundary():
    # 2026-12-31 is the Thursday of ISO week 53 of 2026 (2026 is a 53-week year).
    assert iso_week(dt.date(2026, 12, 31)) == (2026, 53)


def test_iso_week_new_year_day_belongs_to_prior_iso_year():
    # 2027-01-01 falls in the same ISO week as 2026-12-31: week 53 of 2026,
    # not week 53 (or 1) of 2027.
    assert iso_week(dt.date(2027, 1, 1)) == (2026, 53)


def test_iso_week_early_january_belongs_to_prior_iso_year():
    # 2022-01-01 is a Saturday, belonging to ISO week 52 of 2021.
    assert iso_week(dt.date(2022, 1, 1)) == (2021, 52)


def test_add_business_days_skips_weekend():
    assert add_business_days(dt.date(2026, 12, 18), 1) == dt.date(2026, 12, 21)


def test_add_zero_business_days():
    assert add_business_days(dt.date(2026, 12, 18), 0) == dt.date(2026, 12, 18)


@pytest.mark.parametrize(
    "seconds,expected",
    [
        (0, "0s"),
        (45, "45s"),
        (60, "1m"),
        (5400, "1h 30m"),
        (3600, "1h"),
        (183600, "2d 3h"),
        (86400, "1d"),
        (90061, "1d 1h"),
    ],
)
def test_humanize_duration(seconds, expected):
    assert humanize_duration(seconds) == expected


def test_humanize_duration_negative_raises():
    with pytest.raises(ValueError):
        humanize_duration(-1)
