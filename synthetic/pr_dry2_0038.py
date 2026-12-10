"""Synthetic PR dry2/0038 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 38


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 76


def test_deliberate_failure():
    assert False, "DELIBERATE_FAILURE run=dry2 seq=38 stage=pr"
