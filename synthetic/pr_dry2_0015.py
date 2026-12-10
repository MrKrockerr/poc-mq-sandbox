"""Synthetic PR dry2/0015 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 15


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 30
