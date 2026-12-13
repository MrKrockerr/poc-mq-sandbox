"""Small numeric helpers."""

from collections.abc import Iterable


def clamp(value: float, lo: float, hi: float) -> float:
    """Limit value to the range [lo, hi]."""
    if lo > hi:
        raise ValueError(f"lo ({lo!r}) must be <= hi ({hi!r})")
    return max(lo, min(hi, value))


def mean(values: Iterable[float]) -> float:
    """Arithmetic mean of a non-empty iterable (incl. generators)."""
    total = 0.0
    count = 0
    for v in values:
        total += v
        count += 1
    if count == 0:
        raise ValueError("mean of empty iterable")
    return total / count


def median(values: list[float]) -> float:
    """Median of a non-empty list; even lengths average the middle two."""
    if not values:
        raise ValueError("median of empty list")
    ordered = sorted(values)
    mid = len(ordered) // 2
    if len(ordered) % 2 == 0:
        return (ordered[mid - 1] + ordered[mid]) / 2
    return ordered[mid]


def safe_div(a: float, b: float, default: float | None = None) -> float | None:
    """Divide a by b, returning default (None unless given) on division by zero."""
    if b == 0:
        return default
    return a / b


def is_prime(n: int) -> bool:
    """Return True when n is prime, using 6k±1 trial division."""
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    d = 5
    limit = int(n**0.5)
    while d <= limit:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def total(values: Iterable[float]) -> float:
    """Sum any iterable of numbers."""
    return sum(values)
