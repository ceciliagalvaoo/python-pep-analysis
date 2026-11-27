"""Tests for following a PEP file across renames in the history."""

from pep_analysis.extract import _assign_lineages
from pep_analysis.gitio import Commit, FileChange

BLOB = "1" * 40


def _commit(sha: str, ts: int, *changes: FileChange) -> Commit:
    day = f"2000-01-{ts + 1:02d}"
    return Commit(sha * 40, ts, ts, day, day, (), list(changes))


def test_follows_txt_to_rst_and_move_into_peps_dir():
    # Newest first, as `git log` returns them.
    commits = [
        _commit("d", 4, FileChange("R", "pep-0008.rst", "peps/pep-0008.rst", BLOB)),
        _commit("c", 3, FileChange("R", "pep-0008.txt", "pep-0008.rst", BLOB)),
        _commit("b", 2, FileChange("M", "pep-0008.txt", "pep-0008.txt", BLOB)),
        _commit("a", 1, FileChange("A", "pep-0008.txt", "pep-0008.txt", BLOB)),
    ]
    events = _assign_lineages(commits, {8})
    assert [c.sha[0] for c, _ in events[8]] == ["d", "c", "b", "a"]


def test_follows_rename_from_a_non_pep_name():
    commits = [
        _commit("c", 3, FileChange("M", "pep-0999.txt", "pep-0999.txt", BLOB)),
        _commit("b", 2, FileChange("R", "draft-idea.txt", "pep-0999.txt", BLOB)),
        _commit("a", 1, FileChange("A", "draft-idea.txt", "draft-idea.txt", BLOB)),
        _commit("z", 0, FileChange("M", "other.txt", "other.txt", BLOB)),
    ]
    events = _assign_lineages(commits, {999})
    assert [c.sha[0] for c, _ in events[999]] == ["c", "b", "a"]


def test_ignores_pep_numbers_not_in_the_pinned_tree():
    commits = [_commit("a", 1, FileChange("A", "pep-0123.txt", "pep-0123.txt", BLOB))]
    assert _assign_lineages(commits, {8}) == {}


def test_file_swap_attributes_older_history_to_the_other_pep(monkeypatch):
    from pep_analysis import config  # noqa: PLC0415 - patched below

    swap = "s" * 40
    monkeypatch.setattr(
        config, "FILE_SWAPS", {swap: (("pep-0404.txt", 405), ("pep-0405.txt", 404))}
    )
    commits = [
        _commit("c", 3, FileChange("M", "pep-0404.txt", "pep-0404.txt", BLOB)),
        _commit("s", 2, FileChange("M", "pep-0404.txt", "pep-0404.txt", BLOB)),
        _commit("b", 1, FileChange("A", "pep-0404.txt", "pep-0404.txt", BLOB)),
        _commit("a", 0, FileChange("A", "pep-0405.txt", "pep-0405.txt", BLOB)),
    ]
    events = _assign_lineages(commits, {404, 405})
    assert [c.sha[0] for c, _ in events[404]] == ["c", "s", "a"]
    assert [c.sha[0] for c, _ in events[405]] == ["b"]
