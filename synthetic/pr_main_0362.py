"""Synthetic PR main/0362 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 362


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 724


def test_deliberate_failure():
    assert False, "DELIBERATE_FAILURE run=main seq=362 stage=pr"
