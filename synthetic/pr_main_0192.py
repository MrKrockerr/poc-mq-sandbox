"""Synthetic PR main/0192 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 192


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 384
