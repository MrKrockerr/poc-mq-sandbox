"""Synthetic PR main/0100 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 100


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 200
