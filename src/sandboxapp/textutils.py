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


_SMALL_WORDS = {"a", "of", "the"}


def title_case(text: str) -> str:
    """Capitalise the first letter of every word, keeping small words
    ('a', 'of', 'the') lowercase unless they are the first or last word.
    """
    words = text.split()
    last = len(words) - 1
    result = []
    for i, w in enumerate(words):
        lowered = w.lower()
        if i not in (0, last) and lowered in _SMALL_WORDS:
            result.append(lowered)
        else:
            result.append(lowered[:1].upper() + lowered[1:])
    return " ".join(result)


def reverse_words(text: str) -> str:
    """Reverse the order of words."""
    return " ".join(reversed(text.split()))


def normalize_whitespace(text: str) -> str:
    """Collapse runs of whitespace into a single space and strip the ends."""
    return re.sub(r"\s+", " ", text).strip()
