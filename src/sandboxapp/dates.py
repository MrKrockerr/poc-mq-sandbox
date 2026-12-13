"""Small date and duration helpers."""

import datetime as dt
import re
from typing import Iterable, Optional

_UNITS = {"w": 604800, "d": 86400, "h": 3600, "m": 60, "s": 1}
_DURATION_RE = re.compile(r"(\d+[wdhms])+")


def parse_duration(text: str) -> int:
    """Parse strings like '1h30m', '45s', or '2w3d' into seconds.

    Raises ValueError for empty, negative, or malformed input (e.g. '1x', 'h1').

    >>> parse_duration("1h30m")
    5400
    >>> parse_duration("45s")
    45
    >>> parse_duration("2w3d")
    1468800
    """
    if not text:
        raise ValueError("duration string must not be empty")
    if not _DURATION_RE.fullmatch(text):
        raise ValueError(f"invalid duration string: {text!r}; expected a format like '2w3d1h30m45s'")
    return sum(int(n) * _UNITS[u] for n, u in re.findall(r"(\d+)([wdhms])", text))


def business_days_between(
    start: dt.date, end: dt.date, holidays: Optional[Iterable[dt.date]] = None
) -> int:
    """Count Monday-Friday days in [start, end), excluding any dates in `holidays`.

    >>> import datetime as dt
    >>> business_days_between(dt.date(2026, 12, 14), dt.date(2026, 12, 21))
    5
    """
    excluded = set(holidays) if holidays is not None else set()
    days = 0
    current = start
    while current < end:
        if current.weekday() < 5 and current not in excluded:
            days += 1
        current += dt.timedelta(days=1)
    return days


def humanize_duration(seconds: int) -> str:
    """Format a duration in seconds as a short string, e.g. '1h 30m', '45s', '2d 3h'.

    Shows the two largest non-zero units. Raises ValueError for negative input.

    >>> humanize_duration(5400)
    '1h 30m'
    >>> humanize_duration(0)
    '0s'
    """
    if seconds < 0:
        raise ValueError("duration must be non-negative")
    if seconds == 0:
        return "0s"
    units = (("d", 86400), ("h", 3600), ("m", 60), ("s", 1))
    parts = []
    remaining = seconds
    for suffix, size in units:
        value, remaining = divmod(remaining, size)
        if value:
            parts.append(f"{value}{suffix}")
    return " ".join(parts[:2])


def iso_week(day: dt.date) -> tuple:
    """Return (ISO year, ISO week number) for a date.

    Pairing the week number with the ISO year (rather than `day.year`) avoids
    off-by-one-year bugs at year boundaries, e.g. 2027-01-01 falls in ISO
    week 53 of 2026, not week 53 of 2027.

    >>> import datetime as dt
    >>> iso_week(dt.date(2026, 12, 14))
    (2026, 51)
    """
    iso_year, week, _ = day.isocalendar()
    return (iso_year, week)


def add_business_days(start: dt.date, n: int) -> dt.date:
    """Move forward n business days from start.

    >>> import datetime as dt
    >>> add_business_days(dt.date(2026, 12, 18), 1)
    datetime.date(2026, 12, 21)
    """
    current = start
    while n > 0:
        current += dt.timedelta(days=1)
        if current.weekday() < 5:
            n -= 1
    return current
