"""Day 1 proof: passes the PR check, fails in the merge queue on purpose."""
import os


def test_deliberate_failure():
    assert os.environ.get("GITHUB_EVENT_NAME") != "merge_group", "DELIBERATE_FAILURE day1 stage=queue"
