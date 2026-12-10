"""Synthetic PR dry2/0011 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 11


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 22
