"""Synthetic PR main/0313 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 313


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 626


def test_deliberate_failure():
    assert os.environ.get("GITHUB_EVENT_NAME") != "merge_group", "DELIBERATE_FAILURE run=main seq=313 stage=queue"
