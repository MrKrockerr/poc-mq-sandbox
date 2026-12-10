"""Synthetic PR dry2/0030 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 30


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 60
