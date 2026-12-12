"""Synthetic PR main/0155 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 155


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 310


def test_deliberate_failure():
    assert False, "DELIBERATE_FAILURE run=main seq=155 stage=pr"
