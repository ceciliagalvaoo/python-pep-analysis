"""Tests for era assignment and the time-to-decision population."""

import datetime as dt
import os

from pep_analysis import analyse, config


def test_era_boundaries_are_inclusive_starts():
    assert analyse.era_of(dt.date(2018, 7, 11)) == "bdfl"
    assert analyse.era_of(dt.date(2018, 7, 12)) == "interregnum"
    assert analyse.era_of(dt.date(2019, 2, 3)) == "interregnum"
    assert analyse.era_of(dt.date(2019, 2, 4)) == "steering_council"


def test_timed_excludes_relabels_first_commit_decisions_and_drafts():
    base = {
        "status": "Final",
        "decision_date": "2020-01-01",
        "decision_at_first_commit": False,
        "relabelled_from_active": False,
    }
    assert analyse.timed(base)
    assert not analyse.timed(base | {"relabelled_from_active": True})
    assert not analyse.timed(base | {"decision_at_first_commit": True})
    assert not analyse.timed(base | {"status": "Draft"})


def test_matplotlib_cache_is_inside_repo_but_outside_output():
    from pep_analysis import charts  # noqa: F401, PLC0415 - sets MPLCONFIGDIR on import

    cache = os.environ["MPLCONFIGDIR"]
    assert cache.startswith(str(config.REPO_ROOT))
    assert not cache.startswith(str(config.OUTPUT_DIR))


def test_open_ages_measured_to_pinned_date(tmp_path):
    t = analyse.Tables(tmp_path)
    peps = [
        {"status": "Draft", "created": "2026-11-13"},
        {"status": "Draft", "created": "2026-11-03"},
        {"status": "Final", "created": "2000-01-01"},
    ]
    analyse._open_ages(t, peps, dt.date(2026, 11, 23))
    assert t.numbers["open.age_days.Draft.n"] == 2
    assert t.numbers["open.age_days.Draft.median"] == 15
    assert t.numbers["open.age_days.Deferred.n"] == 0


def test_spot_check_list_covers_the_required_peps():
    assert {1, 8, 13, 250, 357, 404, 418, 572, 618} <= set(config.SPOT_CHECK_PEPS)
    assert list(config.SPOT_CHECK_PEPS) == sorted(set(config.SPOT_CHECK_PEPS))


def _pep(number, status, decision_date, path=()):
    return {
        "number": number,
        "status": status,
        "decision_date": decision_date,
        "status_path": list(path),
    }


def test_withdrawn_first_use_and_rejections_before_it(tmp_path):
    from pep_analysis.cleaning import CleaningLog  # noqa: PLC0415

    t, log = analyse.Tables(tmp_path), CleaningLog()
    peps = [
        _pep(1, "Rejected", "2004-01-01", [("2003-01-01", "Draft"), ("2004-01-01", "Rejected")]),
        _pep(2, "Withdrawn", "2005-05-28", [("2005-05-28", "Withdrawn")]),
        _pep(3, "Rejected", "2006-01-01", [("2006-01-01", "Rejected")]),
        _pep(4, "Final", "2008-01-01", [("2006-02-01", "Withdrawn"), ("2008-01-01", "Final")]),
    ]
    analyse._withdrawn_history(t, peps, log)
    assert t.numbers["withdrawn.first_use_date"] == "2005-05-28"
    assert t.numbers["withdrawn.first_use_pep"] == 2
    assert t.numbers["withdrawn.peps_withdrawn_before_pep1_listing"] == 2
    assert t.numbers["withdrawn.rejected_before_first_use"] == 1
    assert t.numbers["withdrawn.rejected_before_pep1_listing"] == 2
    assert log.rules["analysis_rejected_before_first_withdrawn_use"].affected == 1


def test_delegate_by_period_splits_bdfl_era_at_header_date(tmp_path):
    from pep_analysis.cleaning import CleaningLog  # noqa: PLC0415

    t = analyse.Tables(tmp_path)
    peps = [_pep(n, "Final", "2012-05-05") for n in range(20)]
    peps += [_pep(100 + n, "Rejected", "2012-05-06") for n in range(20)]
    delegates = {p["number"]: (["x"] if p["number"] in (0, 100, 101) else []) for p in peps}
    people = analyse.People({}, {}, delegates, {}, {}, {})
    analyse._delegate_by_period(t, peps, people, CleaningLog())
    assert t.numbers["delegate_by_period.bdfl_before_delegate_header.with_delegate"] == 1
    assert t.numbers["delegate_by_period.bdfl_after_delegate_header.with_delegate_pct"] == 10
    assert t.numbers["delegate_by_period.interregnum.with_delegate_pct"] is None
