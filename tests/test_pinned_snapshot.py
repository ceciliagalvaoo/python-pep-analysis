"""Tests proving that results come from the pinned commit only.

These tests need the clone in data/peps (run `uv run pep-analysis fetch` first); they are
skipped when it is missing.
"""

import datetime as dt
import subprocess

import pytest

from pep_analysis import config, extract, gitio

pytestmark = [
    pytest.mark.git,
    pytest.mark.skipif(
        not gitio.commit_exists(config.PEPS_CLONE_DIR, config.PEPS_COMMIT),
        reason="python/peps clone with the pinned commit not available",
    ),
]

# An older commit of python/peps (2020): checking it out in a scratch clone changes HEAD
# and the whole working tree, which must not change any result.
OLD_COMMIT = "a169cac7d59498d3b1d8e611756eac973d0bf402"


def test_git_wrapper_refuses_history_without_explicit_commit():
    with pytest.raises(gitio.GitError, match="no explicit 40-character commit"):
        gitio.run_git(["log", "--oneline"], config.PEPS_CLONE_DIR)
    with pytest.raises(gitio.GitError):
        gitio.run_git(["show", "HEAD:peps/pep-0001.rst"], config.PEPS_CLONE_DIR)
    with pytest.raises(gitio.GitError):
        gitio.run_git(["ls-tree", "-r", "HEAD"], config.PEPS_CLONE_DIR)


def test_pinned_tree_has_expected_pep_files():
    files = [p for p, _ in gitio.ls_tree(config.PEPS_CLONE_DIR) if p.startswith("peps/pep-")]
    assert sum(1 for p in files if extract.PEP_PATH.match(p)) == 748


def test_results_do_not_depend_on_head_or_working_tree(tmp_path):
    clone = tmp_path / "peps-scratch"
    # --shared reuses the objects of data/peps (no network); the scratch clone lives in
    # pytest's base temp directory inside the repository (see pyproject addopts).
    subprocess.run(
        [
            "git",
            "clone",
            "--quiet",
            "--shared",
            "--no-checkout",
            str(config.PEPS_CLONE_DIR),
            str(clone),
        ],
        check=True,
    )
    subprocess.run(
        [
            "git",
            "-C",
            str(clone),
            "-c",
            "advice.detachedHead=false",
            "checkout",
            "--quiet",
            OLD_COMMIT,
        ],
        check=True,
    )
    # Tamper with the working tree: change a status and add a fake PEP.
    pep8 = clone / "pep-0008.txt"
    pep8.write_text(
        pep8.read_text(encoding="utf-8").replace("Active", "Rejected"), encoding="utf-8"
    )
    (clone / "pep-9999.rst").write_text("PEP: 9999\nStatus: Final\n\n", encoding="utf-8")

    reference = tmp_path / "reference"
    scratch = tmp_path / "scratch"
    extract.extract(config.PEPS_CLONE_DIR, reference)
    extract.extract(clone, scratch)
    for name in ("peps.json", "cleaning_extract.json"):
        assert (reference / name).read_bytes() == (scratch / name).read_bytes(), name


@pytest.fixture(scope="module")
def records(tmp_path_factory):
    out = tmp_path_factory.mktemp("extract")
    return {r.number: r for r in extract.extract(config.PEPS_CLONE_DIR, out)}


def test_old_preambles_with_non_header_lines_give_real_decisions(records):
    # pep-0250.txt had "Version $Revision$", pep-0357.txt "Last Modified: $Date$".
    assert (records[250].decision_date, records[250].decision_at_first_commit) == (
        "2001-08-14",
        False,
    )
    assert records[357].decision_date == "2006-03-07"


def test_swapped_files_and_parallel_branches(records):
    # PEP 404 must not inherit the venv PEP's (405) history from before the 2011 swap,
    # and status paths must be in date order.
    assert records[404].title == "Python 2.8 Un-release Schedule"
    assert records[404].decision_date == "2011-11-09"
    assert records[418].status_path == [
        ("2012-03-27", "Draft"),
        ("2012-04-29", "Accepted"),
        ("2012-05-01", "Final"),
    ]


def test_local_commit_date_keeps_pep_572_in_the_bdfl_era(records):
    from pep_analysis.analyse import era_of  # noqa: PLC0415

    # Committed 2018-07-11 17:54 -0700, which is 2018-07-12 in UTC.
    assert records[572].decision_date == "2018-07-11"
    assert era_of(dt.date.fromisoformat(records[572].decision_date)) == "bdfl"


def test_active_to_final_relabels_are_flagged(records):
    relabelled = sorted(n for n, r in records.items() if r.relabelled_from_active)
    assert len(relabelled) == 35
    assert 8100 in relabelled  # election PEP, relabelled in 5bdec964 (2023)
    assert not records[572].relabelled_from_active
