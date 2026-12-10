"""Small text helpers."""

import re


def slug(text: str) -> str:
    """Lowercase, and join runs of letters and digits with single dashes."""
    return "-".join(re.findall(r"[a-z0-9]+", text.lower()))


def truncate(text: str, width: int, suffix: str = "...") -> str:
    """Cut text to at most `width` characters, adding `suffix` when cut."""
    if len(text) <= width:
        return text
    if width <= len(suffix):
        return suffix[:width]
    return text[: width - len(suffix)] + suffix


def word_count(text: str) -> int:
    """Count whitespace-separated words."""
    return len(text.split())


def title_case(text: str) -> str:
    """Capitalise the first letter of every word."""
    return " ".join(w[:1].upper() + w[1:].lower() for w in text.split())


def reverse_words(text: str) -> str:
    """Reverse the order of words."""
    return " ".join(reversed(text.split()))
