"""PNG charts built from the tables in output/ (never from the raw data directly)."""

from __future__ import annotations

import csv
import json
import os
from typing import TYPE_CHECKING, Any

from pep_analysis import config

if TYPE_CHECKING:
    from pathlib import Path

# Matplotlib writes a font cache to ~/.config or ~/.cache by default; keep it inside the
# repository in the git-ignored .cache/ (not in output/, whose files must be identical
# between runs) so nothing is written outside the project.
os.environ["MPLCONFIGDIR"] = str(config.REPO_ROOT / ".cache" / "matplotlib")

import matplotlib as mpl  # must be imported after setting MPLCONFIGDIR

mpl.use("Agg")
import matplotlib.pyplot as plt

# Fixed style so output does not depend on a user matplotlibrc.
plt.rcdefaults()
mpl.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "figure.dpi": 100,
        "savefig.dpi": 120,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "svg.hashsalt": "pep-analysis",
    }
)
# PNG metadata would otherwise contain the matplotlib version string only; dropping it keeps
# files identical across patch releases of the same pinned version.
_SAVE_KW: dict[str, Any] = {"metadata": {"Software": None}, "bbox_inches": "tight"}

COLOURS = {
    "Accepted/Final": "#2a9d8f",
    "Active": "#8ab17d",
    "Rejected": "#e76f51",
    "Withdrawn": "#f4a261",
    "Deferred": "#e9c46a",
    "Superseded": "#9c89b8",
    "Draft": "#bdbdbd",
}


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _era_lines(ax: Any) -> None:
    for _eid, day, label in config.PROCESS_CHANGES:
        x = day.year + (day.timetuple().tm_yday - 1) / 365.25
        ax.axvline(x, color="#555555", linestyle="--", linewidth=0.8)
        ax.text(x, ax.get_ylim()[1], f" {label}", rotation=90, va="top", ha="right", fontsize=7)


def _save(fig: Any, path: Path) -> None:
    fig.savefig(path, **_SAVE_KW)
    plt.close(fig)


def _bars_by_year(
    path: Path, by_year: list[dict[str, str]], spec: list[tuple[str, str]], ylabel: str, title: str
) -> None:
    """Stacked bars per year; spec = [(legend label/colour key, CSV column)]."""
    years = [int(r["Year"]) + 0.5 for r in by_year]
    fig, ax = plt.subplots(figsize=(8, 3.6))
    bottom = [0] * len(years)
    for group, column in spec:
        vals = [int(r[column]) for r in by_year]
        ax.bar(years, vals, width=0.9, bottom=bottom, label=group, color=COLOURS[group])
        bottom = [b + v for b, v in zip(bottom, vals, strict=True)]
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    # Head-room above the tallest bar for the legend (left) and era labels (right).
    ax.set_ylim(0, max(bottom) * 1.45)
    ax.legend(fontsize=7, ncols=4, loc="upper left")
    _era_lines(ax)
    _save(fig, path)


def _outcomes_chart(path: Path, tables: Path) -> None:
    rows = [r for r in _read_csv(tables / "outcomes_by_status.csv") if r["Status"] != "Total"]
    fig, ax = plt.subplots(figsize=(6, 3.2))
    labels = [r["Status"] for r in rows][::-1]
    values = [int(r["PEPs"]) for r in rows][::-1]
    ax.barh(labels, values, color="#457b9d")
    for y, v in enumerate(values):
        ax.text(v + 3, y, str(v), va="center", fontsize=8)
    ax.set_xlabel("PEPs (current status at the pinned commit)")
    ax.set_title("Outcomes of all PEPs")
    _save(fig, path)


def _authors_chart(path: Path, by_year: list[dict[str, str]]) -> None:
    years = [int(r["Year"]) + 0.5 for r in by_year]
    fig, ax = plt.subplots(figsize=(8, 3.6))
    for column, marker, label in (
        ("Active authors", "o", "Authors of PEPs created that year"),
        ("New authors", "s", "First-time authors"),
    ):
        ax.plot(years, [int(r[column]) for r in by_year], marker=marker, ms=3, label=label)
    ax.set_ylabel("People")
    ax.set_title("Authors per year (by Created year of their PEPs)")
    ax.legend(fontsize=7)
    _era_lines(ax)
    _save(fig, path)


def _time_chart(path: Path, tdec: dict[str, list[int]]) -> None:
    order = [
        g
        for g in ("Accepted/Final", "Rejected", "Withdrawn", "Deferred", "Superseded")
        if tdec.get(g)
    ]
    fig, ax = plt.subplots(figsize=(6, 3.6))
    ax.boxplot(
        [[d / 365.25 for d in tdec[g]] for g in order],
        tick_labels=[f"{g}\n(n={len(tdec[g])})" for g in order],
        showfliers=True,
    )
    ax.set_ylabel("Years from Created to decision commit")
    ax.set_title("Time to decision by outcome")
    _save(fig, path)


def _lorenz_chart(path: Path, author_credits: list[int]) -> None:
    # Lorenz curve: authors sorted by number of PEPs (ascending) against cumulative share.
    total, n = sum(author_credits), len(author_credits)
    xs, ys, acc = [0.0], [0.0], 0
    for i, c in enumerate(sorted(author_credits), 1):
        acc += c
        xs.append(i / n)
        ys.append(acc / total)
    fig, ax = plt.subplots(figsize=(4, 4))
    ax.plot(xs, ys, label="Authorship credits")
    ax.plot([0, 1], [0, 1], linestyle=":", color="#777777", label="Perfect equality")
    ax.set_xlabel("Share of authors (fewest PEPs first)")
    ax.set_ylabel("Share of author credits")
    ax.set_title("Concentration of authorship")
    ax.legend(fontsize=7)
    _save(fig, path)


def make_charts(out_dir: Path) -> list[Path]:
    """Create all charts in output/charts/ and return their paths."""
    cdir = out_dir / "charts"
    cdir.mkdir(parents=True, exist_ok=True)
    tables = out_dir / "tables"
    by_year = _read_csv(tables / "by_year.csv")
    series = json.loads((out_dir / "intermediate" / "series.json").read_text("utf-8"))
    groups = [
        "Accepted/Final",
        "Active",
        "Rejected",
        "Withdrawn",
        "Deferred",
        "Superseded",
        "Draft",
    ]

    _outcomes_chart(cdir / "outcomes.png", tables)
    _bars_by_year(
        cdir / "created_per_year.png",
        by_year,
        [(g, f"cohort {g}") for g in groups],
        "PEPs created (by Created header)",
        "PEPs per creation year, coloured by current outcome",
    )
    _bars_by_year(
        cdir / "decisions_per_year.png",
        by_year,
        [(g, f"{g} decided") for g in ("Accepted/Final", "Rejected", "Withdrawn")],
        "Decisions (year of the decision commit)",
        "Decisions per year",
    )
    _authors_chart(cdir / "authors_per_year.png", by_year)
    _time_chart(cdir / "time_to_decision.png", series["time_created_to_decision"])
    _lorenz_chart(cdir / "lorenz_authors.png", series["author_credits"])
    return sorted(cdir.glob("*.png"))
