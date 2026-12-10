"""Small numeric helpers."""

from collections.abc import Iterable


def clamp(value: float, lo: float, hi: float) -> float:
    """Limit value to the range [lo, hi]."""
    return max(lo, min(hi, value))


def mean(values: list[float]) -> float:
    """Arithmetic mean of a non-empty list."""
    if not values:
        raise ValueError("mean of empty list")
    return sum(values) / len(values)


def median(values: list[float]) -> float:
    """Median of a list (odd lengths only are handled well for now)."""
    ordered = sorted(values)
    return ordered[len(ordered) // 2]


def safe_div(a: float, b: float) -> float | None:
    """Divide a by b, returning None on division by zero."""
    if b == 0:
        return None
    return a / b


def is_prime(n: int) -> bool:
    """Return True when n is prime."""
    if n < 2:
        return False
    for d in range(2, int(n**0.5) + 1):
        if n % d == 0:
            return False
    return True


def total(values: Iterable[float]) -> float:
    """Sum any iterable of numbers."""
    return sum(values)
