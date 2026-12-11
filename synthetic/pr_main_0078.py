"""Synthetic PR main/0078 for the merge-queue POC. Generated; not meaningful code."""
import os

SEQ = 78


def value() -> int:
    return SEQ * 2


def test_value():
    assert value() == 156


def test_deliberate_failure():
    assert os.environ.get("GITHUB_EVENT_NAME") != "merge_group", "DELIBERATE_FAILURE run=main seq=78 stage=queue"
