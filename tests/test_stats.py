"""Tests for the statistics helpers."""

import pytest

from pep_analysis import stats


def test_quartiles_inclusive():
    assert stats.quartiles([1, 2, 3, 4, 5]) == (2.0, 3.0, 4.0)
    assert stats.quartiles([7]) == (7.0, 7.0, 7.0)
    assert stats.quartiles([]) is None


def test_gini_extremes():
    assert stats.gini([1, 1, 1, 1]) == 0
    assert stats.gini([0, 0, 0, 4]) == pytest.approx(0.75)
    assert stats.gini([]) is None


def test_top_share_and_hhi():
    assert stats.top_share([5, 3, 2], 1) == 0.5
    assert stats.hhi([1, 1]) == 0.5


def test_pct_and_rnd():
    assert stats.pct(1, 3) == 33.3
    assert stats.pct(1, 0) is None
    assert stats.rnd(2.0) == 2
    assert isinstance(stats.rnd(2.0), int)
    assert stats.rnd(2.25, 1) == 2.2  # round-half-even, stable across platforms
