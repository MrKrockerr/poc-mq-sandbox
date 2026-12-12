"""Synthetic PR main/0243 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 243


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 486


def test_deliberate_failure():
    assert os.environ.get("GITHUB_EVENT_NAME") != "merge_group", "DELIBERATE_FAILURE run=main seq=243 stage=queue"
