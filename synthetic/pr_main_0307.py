"""Synthetic PR main/0307 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 307


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 614


def test_deliberate_failure():
    assert os.environ.get("GITHUB_EVENT_NAME") != "merge_group", "DELIBERATE_FAILURE run=main seq=307 stage=queue"
