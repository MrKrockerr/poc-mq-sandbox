"""Small date and duration helpers."""

import datetime as dt
import re

_UNITS = {"h": 3600, "m": 60, "s": 1}


def parse_duration(text: str) -> int:
    """Parse strings like '1h30m' or '45s' into seconds.

    Note: no input validation yet; unknown text yields 0.
    """
    return sum(int(n) * _UNITS[u] for n, u in re.findall(r"(\d+)([hms])", text))


def business_days_between(start: dt.date, end: dt.date) -> int:
    """Count Monday-Friday days in [start, end)."""
    days = 0
    current = start
    while current < end:
        if current.weekday() < 5:
            days += 1
        current += dt.timedelta(days=1)
    return days


def iso_week(day: dt.date) -> int:
    """ISO week number of a date."""
    return day.isocalendar()[1]


def add_business_days(start: dt.date, n: int) -> dt.date:
    """Move forward n business days from start."""
    current = start
    while n > 0:
        current += dt.timedelta(days=1)
        if current.weekday() < 5:
            n -= 1
    return current
