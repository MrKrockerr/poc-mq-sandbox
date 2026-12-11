"""Synthetic PR main/0042 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 42


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 84
