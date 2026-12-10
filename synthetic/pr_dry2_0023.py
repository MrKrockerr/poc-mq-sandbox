"""Synthetic PR dry2/0023 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 23


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 46
