import pytest

from sandboxapp.mathutils import clamp, is_prime, mean, median, safe_div, total


def test_clamp_inside():
    assert clamp(5, 0, 10) == 5


def test_clamp_low_and_high():
    assert clamp(-1, 0, 10) == 0
    assert clamp(11, 0, 10) == 10


def test_clamp_invalid_bounds_raises():
    with pytest.raises(ValueError):
        clamp(5, 10, 0)


def test_mean():
    assert mean([1, 2, 3, 4]) == 2.5


def test_mean_empty_raises():
    with pytest.raises(ValueError):
        mean([])


def test_mean_generator():
    assert mean(x for x in [1, 2, 3, 4]) == 2.5


def test_mean_empty_generator_raises():
    with pytest.raises(ValueError):
        mean(x for x in [])


def test_median_odd():
    assert median([3, 1, 2]) == 2


def test_median_even():
    assert median([1, 2, 3, 4]) == 2.5


def test_median_empty_raises():
    with pytest.raises(ValueError):
        median([])


def test_safe_div():
    assert safe_div(6, 3) == 2


def test_safe_div_by_zero():
    assert safe_div(1, 0) is None


def test_safe_div_by_zero_with_default():
    assert safe_div(1, 0, default=0) == 0
    assert safe_div(1, 0, default=-1) == -1


@pytest.mark.parametrize(
    "n,expected",
    [
        (0, False),
        (1, False),
        (2, True),
        (3, True),
        (4, False),
        (9, False),
        (25, False),
        (97, True),
        (7919, True),
        (999999937, True),
    ],
)
def test_is_prime(n, expected):
    assert is_prime(n) is expected


def test_total_generator():
    assert total(x for x in range(5)) == 10
