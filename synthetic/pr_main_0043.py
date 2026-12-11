"""Synthetic PR main/0043 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 43


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 86


def test_deliberate_failure():
    assert os.environ.get("GITHUB_EVENT_NAME") != "merge_group", "DELIBERATE_FAILURE run=main seq=43 stage=queue"
