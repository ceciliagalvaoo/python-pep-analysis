"""Tests for the git wrapper that do not need the clone."""

import pytest

from pep_analysis import gitio


def test_fetch_rejects_abbreviated_commit(tmp_path):
    with pytest.raises(gitio.GitError, match="full 40-character hash"):
        gitio.fetch(tmp_path / "peps", "af21ad1e")


@pytest.mark.parametrize(
    "args",
    [["log"], ["log", "--oneline", "HEAD"], ["show", "main:peps/pep-0001.rst"], ["ls-tree", "-r"]],
)
def test_guard_requires_full_commit(args):
    with pytest.raises(gitio.GitError, match="no explicit 40-character commit"):
        gitio._check_pinned(args)


def test_guard_accepts_pinned_forms():
    pin = "af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58"
    gitio._check_pinned(["log", pin, "--raw"])
    gitio._check_pinned(["show", f"{pin}:peps/pep-0001.rst"])
    gitio._check_pinned(["cat-file", "-t", pin])
