import pytest

from sandboxapp.textutils import reverse_words, slug, title_case, truncate, word_count


def test_slug_basic():
    assert slug("Hello World") == "hello-world"


def test_slug_collapses_punctuation():
    assert slug("a -- b!! c") == "a-b-c"


def test_slug_empty():
    assert slug("") == ""


def test_truncate_short_text_unchanged():
    assert truncate("abc", 10) == "abc"


def test_truncate_adds_suffix():
    assert truncate("abcdefghij", 6) == "abc..."


def test_truncate_tiny_width():
    assert truncate("abcdef", 2) == ".."


@pytest.mark.parametrize("text,count", [("", 0), ("one", 1), ("one two  three", 3)])
def test_word_count(text, count):
    assert word_count(text) == count


def test_title_case():
    assert title_case("hello wORLD") == "Hello World"


def test_reverse_words():
    assert reverse_words("a b c") == "c b a"
