"""Synthetic PR main/0222 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 222


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 444
