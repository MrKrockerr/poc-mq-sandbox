"""Small text helpers."""

import re
import unicodedata


def slugify(text: str) -> str:
    """Lowercase, ASCII-fold, and join runs of non-alphanumerics with '-'."""
    folded = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", folded.lower()).strip("-")


def slug(text: str) -> str:
    """Lowercase, and join runs of letters and digits with single dashes."""
    return "-".join(re.findall(r"[a-z0-9]+", text.lower()))


def truncate(text: str, width: int, suffix: str = "...", word_boundary: bool = False) -> str:
    """Cut text to at most `width` characters, adding `suffix` when cut.

    When `word_boundary` is True, the cut is pulled back to the last
    whitespace boundary so no partial word is kept (falls back to a hard
    cut if the truncated chunk has no whitespace to pull back to).
    """
    if len(text) <= width:
        return text
    if width <= len(suffix):
        return suffix[:width]
    cut = text[: width - len(suffix)]
    if word_boundary and " " in cut:
        cut = cut[: cut.rfind(" ")]
    return cut + suffix


def word_count(text: str) -> int:
    """Count words split on whitespace after stripping punctuation."""
    stripped = re.sub(r"[^\w\s]", "", text, flags=re.UNICODE)
    return len(stripped.split())


def title_case(text: str) -> str:
    """Capitalise the first letter of every word."""
    return " ".join(w[:1].upper() + w[1:].lower() for w in text.split())


def reverse_words(text: str) -> str:
    """Reverse the order of words."""
    return " ".join(reversed(text.split()))
