import datetime as dt

import pytest

from sandboxapp.dates import (
    add_business_days,
    business_days_between,
    humanize_duration,
    iso_week,
    parse_duration,
)


@pytest.mark.parametrize("text,seconds", [("1h", 3600), ("1h30m", 5400), ("45s", 45), ("2m5s", 125)])
def test_parse_duration(text, seconds):
    assert parse_duration(text) == seconds


@pytest.mark.parametrize("text", ["", "1x", "h1", "-1h", "1h-30m", "abc", " 1h"])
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
    assert iso_week(dt.date(2026, 12, 14)) == 51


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
