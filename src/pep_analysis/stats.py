"""Small, dependency-free statistics helpers with explicit, documented definitions."""

from __future__ import annotations

import statistics
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Sequence


def quartiles(values: Sequence[float]) -> tuple[float, float, float] | None:
    """Return (Q1, median, Q3) using the 'inclusive' method (linear interpolation).

    The inclusive method treats the data as the whole population, so for n=1 all three
    are the value itself. Returns None for empty input.
    """
    if not values:
        return None
    if len(values) == 1:
        v = float(values[0])
        return v, v, v
    q1, q2, q3 = statistics.quantiles(sorted(values), n=4, method="inclusive")
    return q1, q2, q3


def summary(values: Sequence[float]) -> dict[str, float | int | None]:
    """n, median, Q1, Q3, IQR, min, max (None when empty)."""
    q = quartiles(values)
    if q is None:
        return dict.fromkeys(("n", "median", "q1", "q3", "iqr", "min", "max"), None) | {"n": 0}
    return {
        "n": len(values),
        "median": q[1],
        "q1": q[0],
        "q3": q[2],
        "iqr": q[2] - q[0],
        "min": float(min(values)),
        "max": float(max(values)),
    }


def gini(counts: Sequence[float]) -> float | None:
    """Gini coefficient of non-negative counts (0 = equal, ->1 = concentrated).

    G = sum_i (2i - n - 1) x_i / (n * sum x), with x sorted ascending and i = 1..n.
    """
    xs = sorted(float(c) for c in counts)
    n, total = len(xs), sum(xs)
    if n == 0 or total == 0:
        return None
    return sum((2 * i - n - 1) * x for i, x in enumerate(xs, 1)) / (n * total)


def hhi(counts: Sequence[float]) -> float | None:
    """Herfindahl-Hirschman index: sum of squared shares (1/n = equal, 1 = monopoly)."""
    total = sum(counts)
    if total == 0:
        return None
    return sum((c / total) ** 2 for c in counts)


def top_share(counts: Sequence[float], n: int) -> float | None:
    """Share of the total held by the n largest counts."""
    total = sum(counts)
    if total == 0:
        return None
    return sum(sorted(counts, reverse=True)[:n]) / total


def pct(part: float, whole: float) -> float | None:
    """Percentage rounded to one decimal, None if the denominator is 0."""
    if whole == 0:
        return None
    return round(100 * part / whole, 1)


def rnd(value: float | None, digits: int = 1) -> float | int | None:
    """Round for output; integral values become int so they print without '.0'."""
    if value is None:
        return None
    r = round(float(value), digits)
    return int(r) if r == int(r) else r
