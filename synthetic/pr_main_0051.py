"""Synthetic PR main/0051 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 51


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 102


def test_deliberate_failure():
    assert False, "DELIBERATE_FAILURE run=main seq=51 stage=pr"
