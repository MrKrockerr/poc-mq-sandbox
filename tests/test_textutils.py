import pytest

from sandboxapp.textutils import (
    normalize_whitespace,
    reverse_words,
    slug,
    slugify,
    title_case,
    truncate,
    word_count,
)


@pytest.mark.parametrize(
    "text,expected",
    [
        ("Hello World", "hello-world"),
        ("a -- b!! c", "a-b-c"),
        ("", ""),
    ],
)
def test_slug(text, expected):
    assert slug(text) == expected


@pytest.mark.parametrize(
    "text,expected",
    [
        ("Hello World", "hello-world"),
        ("a -- b!! c", "a-b-c"),
        ("--Hello--", "hello"),
        ("Café déjà vu", "cafe-deja-vu"),
        ("Ñandú", "nandu"),
        ("", ""),
    ],
)
def test_slugify(text, expected):
    assert slugify(text) == expected


@pytest.mark.parametrize(
    "text",
    [
        "",
        "already-a-slug",
        "Hello World",
        "--Hello--",
        "Café déjà vu",
        "Ñandú",
        "a -- b!! c",
        "   ---   ",
        "123 456",
        "ALL CAPS!!!",
        "emoji 🎉 party 🚀",
        "münchen straße",
        "a-a-a---a",
        "日本語 text",
        "Mixed_Case-With.Dots",
    ],
)
def test_slugify_is_idempotent(text):
    once = slugify(text)
    twice = slugify(once)
    assert twice == once


@pytest.mark.parametrize(
    "text,width,word_boundary,expected",
    [
        ("abc", 10, False, "abc"),
        ("abcdefghij", 6, False, "abc..."),
        ("abcdef", 2, False, ".."),
        ("hello world foo", 10, True, "hello..."),
        ("abcdefghij", 6, True, "abc..."),
        ("abc", 10, True, "abc"),
    ],
)
def test_truncate(text, width, word_boundary, expected):
    assert truncate(text, width, word_boundary=word_boundary) == expected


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


def test_title_case_small_words_lowercase_in_middle():
    assert title_case("lord of the rings") == "Lord of the Rings"


def test_title_case_small_word_capitalised_at_start_and_end():
    assert title_case("a tale of a city") == "A Tale of a City"
    assert title_case("day of the a") == "Day of the A"


def test_reverse_words():
    assert reverse_words("a b c") == "c b a"


@pytest.mark.parametrize(
    "text,expected",
    [
        ("  hello   world  ", "hello world"),
        ("a\t\tb\n\nc", "a b c"),
        ("already normal", "already normal"),
        ("", ""),
        ("   ", ""),
        ("single", "single"),
    ],
)
def test_normalize_whitespace(text, expected):
    assert normalize_whitespace(text) == expected
