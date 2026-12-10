"""Synthetic PR dry2/0024 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 24


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 48
