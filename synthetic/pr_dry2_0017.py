"""Synthetic PR dry2/0017 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 17


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 34


def test_deliberate_failure():
    assert os.environ.get("GITHUB_EVENT_NAME") != "merge_group", "DELIBERATE_FAILURE run=dry2 seq=17 stage=queue"
