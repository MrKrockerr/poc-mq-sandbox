import pytest

from sandboxapp.textutils import (
    reverse_words,
    slug,
    slugify,
    title_case,
    truncate,
    word_count,
)


def test_slug_basic():
    assert slug("Hello World") == "hello-world"


def test_slug_collapses_punctuation():
    assert slug("a -- b!! c") == "a-b-c"


def test_slug_empty():
    assert slug("") == ""


def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"


def test_slugify_collapses_punctuation():
    assert slugify("a -- b!! c") == "a-b-c"


def test_slugify_strips_leading_and_trailing_dashes():
    assert slugify("--Hello--") == "hello"


def test_slugify_unicode_accents():
    assert slugify("Café déjà vu") == "cafe-deja-vu"


def test_slugify_unicode_other_scripts():
    assert slugify("Ñandú") == "nandu"


def test_slugify_empty():
    assert slugify("") == ""


def test_truncate_short_text_unchanged():
    assert truncate("abc", 10) == "abc"


def test_truncate_adds_suffix():
    assert truncate("abcdefghij", 6) == "abc..."


def test_truncate_tiny_width():
    assert truncate("abcdef", 2) == ".."


def test_truncate_word_boundary_keeps_whole_words():
    assert truncate("hello world foo", 10, word_boundary=True) == "hello..."


def test_truncate_word_boundary_no_whitespace_falls_back_to_hard_cut():
    assert truncate("abcdefghij", 6, word_boundary=True) == "abc..."


def test_truncate_word_boundary_short_text_unchanged():
    assert truncate("abc", 10, word_boundary=True) == "abc"


@pytest.mark.parametrize(
    "text,count",
    [
        ("", 0),
        ("one", 1),
        ("one two  three", 3),
        ("Hello, world!", 2),
        ("don't stop", 2),
        ("...", 0),
        ("one, two, three.", 3),
    ],
)
def test_word_count(text, count):
    assert word_count(text) == count


def test_title_case():
    assert title_case("hello wORLD") == "Hello World"


def test_reverse_words():
    assert reverse_words("a b c") == "c b a"
