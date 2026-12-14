"""Synthetic PR main/0032 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 32


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 64
