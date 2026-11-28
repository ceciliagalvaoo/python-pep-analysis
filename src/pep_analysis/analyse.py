"""Metrics on the extracted PEP records: outcomes, time, participation, change over time.

Reads output/intermediate/peps.json (written by `extract`) and writes:
- output/tables/*.csv and *.md  (every table the report may quote)
- output/numbers.json            (every scalar the report may quote, flat dotted keys)
- output/cleaning_log.{md,csv}, output/excluded_records.csv
"""

from __future__ import annotations

import csv
import datetime as dt
import json
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

from pep_analysis import config, normalise, stats
from pep_analysis.cleaning import CleaningLog

if TYPE_CHECKING:
    from collections.abc import Iterable, Sequence
    from pathlib import Path

# Reporting order of statuses and outcome groups.
STATUS_ORDER = [
    "Final",
    "Accepted",
    "Provisional",
    "Active",
    "Rejected",
    "Withdrawn",
    "Deferred",
    "Superseded",
    "Draft",
]
YES = ("Accepted", "Provisional", "Final")
GROUP_ORDER = ["Accepted/Final", "Rejected", "Withdrawn", "Deferred", "Superseded", "Active"]
TYPE_ORDER = ["Standards Track", "Informational", "Process"]


def outcome_group(status: str) -> str:
    """Outcome group used for time-to-decision (Accepted, Provisional, Final merged)."""
    return "Accepted/Final" if status in YES else status


def _date(value: str | None) -> dt.date | None:
    return dt.date.fromisoformat(value) if value else None


def era_bounds() -> list[tuple[str, str, dt.date | None, dt.date | None]]:
    """(era id, label, start inclusive, end exclusive) from config.PROCESS_CHANGES."""
    out: list[tuple[str, str, dt.date | None, dt.date | None]] = []
    starts: list[tuple[str, str, dt.date | None]] = [(*config.FIRST_ERA, None)]
    starts += [(eid, label, d) for eid, d, label in config.PROCESS_CHANGES]
    for i, (eid, label, start) in enumerate(starts):
        end = starts[i + 1][2] if i + 1 < len(starts) else None
        out.append((eid, label, start, end))
    return out


def era_of(day: dt.date | None) -> str | None:
    """Era id containing `day`."""
    if day is None:
        return None
    for eid, _label, start, end in era_bounds():
        if (start is None or day >= start) and (end is None or day < end):
            return eid
    return None  # pragma: no cover - eras cover all dates


def _host_class(text: str | None) -> set[str]:
    """Classify discussion venues referenced in a header value."""
    found: set[str] = set()
    if not text:
        return found
    low = text.lower()
    if "discuss.python.org" in low:
        found.add("discourse")
    if "mail.python.org" in low or "python.org/pipermail" in low or "@python.org" in low:
        found.add("mailing_list")
    if "github.com" in low:
        found.add("github")
    return found


@dataclass
class Tables:
    """Collects tables and numbers and writes them deterministically."""

    out_dir: Path
    numbers: dict[str, Any] = field(default_factory=dict)
    names: list[str] = field(default_factory=list)
    # Raw series used only by the charts (not quoted in the report).
    series: dict[str, Any] = field(default_factory=dict)

    def table(self, name: str, header: Sequence[str], rows: Iterable[Sequence[Any]]) -> None:
        """Write output/tables/<name>.csv and .md."""
        rows = [list(r) for r in rows]
        tdir = self.out_dir / "tables"
        tdir.mkdir(parents=True, exist_ok=True)
        with (tdir / f"{name}.csv").open("w", newline="", encoding="utf-8") as fh:
            writer = csv.writer(fh, lineterminator="\n")
            writer.writerow(header)
            writer.writerows([[_fmt(v) for v in r] for r in rows])
        aligns = [
            "---:" if rows and all(_is_num(r[i]) for r in rows) else "---"
            for i in range(len(header))
        ]
        lines = ["| " + " | ".join(header) + " |", "|" + "|".join(aligns) + "|"]
        lines += ["| " + " | ".join(_fmt(v) for v in r) + " |" for r in rows]
        (tdir / f"{name}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        self.names.append(name)

    def num(self, key: str, value: Any) -> None:
        """Record a scalar for numbers.json."""
        if isinstance(value, float):
            value = stats.rnd(value, 3 if abs(value) < 1 else 1)
        self.numbers[key] = value

    def write_numbers(self) -> None:
        """Write numbers.json with sorted keys."""
        (self.out_dir / "numbers.json").write_text(
            json.dumps(self.numbers, indent=1, sort_keys=True, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        (self.out_dir / "intermediate" / "series.json").write_text(
            json.dumps(self.series, indent=1, sort_keys=True) + "\n", encoding="utf-8"
        )


def _is_num(v: Any) -> bool:
    return isinstance(v, int | float) or v is None or v == ""


def _fmt(v: Any) -> str:
    """Stable text formatting: ints as-is, floats with one decimal, None as empty."""
    if v is None:
        return ""
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, float):
        r = stats.rnd(v, 3 if abs(v) < 1 and v != 0 else 1)
        return str(r)
    return str(v)


def _days(a: dt.date | None, b: dt.date | None) -> int | None:
    return (b - a).days if a and b else None


# ============================================================================ main


def analyse(intermediate: Path, out_dir: Path) -> dict[str, Any]:
    """Run all metrics; return numbers."""
    records: list[dict[str, Any]] = json.loads((intermediate / "peps.json").read_text("utf-8"))
    log = CleaningLog.from_json(intermediate / "cleaning_extract.json")
    t = Tables(out_dir)
    t.num("pinned.commit", config.PEPS_COMMIT)
    meta = json.loads((intermediate / "meta.json").read_text("utf-8"))
    pinned_date = dt.date.fromisoformat(meta["pinned_commit_date"])
    t.num("pinned.commit_date", meta["pinned_commit_date"])
    t.num("corpus.pep_files", len(records))

    # ---- analysis population ------------------------------------------------------------
    r_fool = log.rule(
        "analysis_april_fool",
        "analysis",
        "excluded",
        "PEPs",
        "Joke PEPs with Status 'April Fool!' (not one of the nine PEP 1 statuses); "
        "excluded from every metric",
    )
    r_apr1 = log.rule(
        "analysis_created_april_1",
        "analysis",
        "info",
        "PEPs",
        "PEPs with a Created date of 1 April that have a regular status; kept (listed so "
        "that jokes with an official status can be checked by hand)",
    )
    peps: list[dict[str, Any]] = []
    for r in records:
        label = f"PEP {r['number']:04d}"
        if r["status"] == "April Fool!":
            r_fool.add(label, f"Status {r['status_raw']!r}: {r['title']}")
            continue
        if r["status"] is None:
            continue  # already logged as status_current_unknown
        if r["created"] and r["created"][5:] == "04-01":
            r_apr1.add(label, f"{r['status']}: {r['title']}")
        peps.append(r)
    t.num("corpus.analysed", len(peps))

    _outcomes(t, peps, log)
    _time(t, peps, log)
    persons = _participation(t, peps, log)
    _by_year(t, peps, persons)
    _eras(t, peps, persons, log)
    _delegate_by_period(t, peps, persons, log)
    _history_quirks(t, peps, log)
    _open_ages(t, peps, pinned_date)
    _spot_checks(t, records, persons)

    out_dir.mkdir(parents=True, exist_ok=True)
    log.write_outputs(out_dir)
    for rule_id, count in log.counts().items():
        t.num(f"cleaning.{rule_id}", count)
    t.write_numbers()
    return t.numbers


# ============================================================================ outcomes


def _no_rate(t: Tables, prefix: str, peps: list[dict[str, Any]]) -> list[Any]:
    counts = Counter(p["status"] for p in peps)
    yes = sum(counts[s] for s in YES)
    rej, wd = counts["Rejected"], counts["Withdrawn"]
    decided = yes + rej + wd
    t.num(f"{prefix}.decided", decided)
    t.num(f"{prefix}.yes", yes)
    t.num(f"{prefix}.rejected", rej)
    t.num(f"{prefix}.withdrawn", wd)
    t.num(f"{prefix}.yes_pct", stats.pct(yes, decided))
    t.num(f"{prefix}.rejected_pct", stats.pct(rej, decided))
    t.num(f"{prefix}.withdrawn_pct", stats.pct(wd, decided))
    t.num(f"{prefix}.no_pct", stats.pct(rej + wd, decided))
    return [
        decided,
        yes,
        rej,
        wd,
        stats.pct(yes, decided),
        stats.pct(rej, decided),
        stats.pct(wd, decided),
        stats.pct(rej + wd, decided),
    ]


def _outcomes(t: Tables, peps: list[dict[str, Any]], log: CleaningLog) -> None:
    counts = Counter(p["status"] for p in peps)
    total = len(peps)
    rows = []
    for s in STATUS_ORDER:
        rows.append([s, counts[s], stats.pct(counts[s], total)])
        t.num(f"outcomes.count.{s}", counts[s])
        t.num(f"outcomes.pct.{s}", stats.pct(counts[s], total))
    rows.append(["Total", total, 100.0])
    t.table("outcomes_by_status", ["Status", "PEPs", "% of PEPs"], rows)

    by_type: dict[str, Counter[str]] = defaultdict(Counter)
    for p in peps:
        by_type[p["type"]][p["status"]] += 1
    t.table(
        "outcomes_by_type",
        ["Status", *TYPE_ORDER, "All"],
        [[s, *(by_type[ty][s] for ty in TYPE_ORDER), counts[s]] for s in STATUS_ORDER]
        + [["Total", *(sum(by_type[ty].values()) for ty in TYPE_ORDER), total]],
    )
    for ty in TYPE_ORDER:
        t.num(f"outcomes.type_total.{ty.replace(' ', '_')}", sum(by_type[ty].values()))

    # "No" rate. Denominator = decided PEPs: those whose current status is an answer to the
    # proposal, i.e. Accepted, Provisional, Final (yes) or Rejected, Withdrawn (no).
    # Draft (open), Deferred (paused), Superseded (replaced after an earlier answer) and
    # Active (living process/informational documents) are not in the denominator.
    header = [
        "Population",
        "Decided",
        "Yes",
        "Rejected",
        "Withdrawn",
        "Yes %",
        "Rejected %",
        "Withdrawn %",
        "No % (Rejected+Withdrawn)",
    ]
    rows = [["All types", *_no_rate(t, "outcomes.all", peps)]]
    st = [p for p in peps if p["type"] == "Standards Track"]
    rows.append(["Standards Track", *_no_rate(t, "outcomes.standards_track", st)])
    ordinary = [p for p in peps if p["number"] not in config.GOVERNANCE_VOTE_PEPS]
    rows.append(
        ["All types, excl. governance vote", *_no_rate(t, "outcomes.excl_governance", ordinary)]
    )
    serious = [p for p in peps if p["number"] not in config.LIKELY_JOKE_PEPS]
    rows.append(["All types, excl. joke PEPs", *_no_rate(t, "outcomes.excl_jokes", serious)])
    r_joke = log.rule(
        "analysis_likely_joke_peps",
        "analysis",
        "flagged",
        "PEPs",
        "PEPs with an official status that are April Fools' jokes by their own text "
        "(created 1 April); kept in all counts, left out in the 'excl. joke PEPs' no-rate "
        "variant",
    )
    for p in peps:
        if p["number"] in config.LIKELY_JOKE_PEPS:
            r_joke.add(
                f"PEP {p['number']:04d}",
                f"{p['status']}: {config.LIKELY_JOKE_PEPS[p['number']]}",
            )
    t.table("no_rate", header, rows)
    _withdrawn_history(t, peps, log)
    # Sensitivity: counting Deferred as "not yes" too (an answer of "not now").
    deferred = counts["Deferred"]
    decided_d = t.numbers["outcomes.all.decided"] + deferred
    t.num("outcomes.all_with_deferred.decided", decided_d)
    t.num(
        "outcomes.all_with_deferred.not_yes_pct",
        stats.pct(counts["Rejected"] + counts["Withdrawn"] + deferred, decided_d),
    )


def _withdrawn_history(t: Tables, peps: list[dict[str, Any]], log: CleaningLog) -> None:
    """When Withdrawn first appears in the status histories, and rejections before it.

    PEP 1 listed Withdrawn only from 2007-06-19, but the status was used earlier. Before
    its first use, an author withdrawal could only be recorded as Rejected (or Deferred).
    """
    uses = sorted(
        (date, p["number"])
        for p in peps
        for date, status in p["status_path"]
        if status == "Withdrawn"
    )
    first_date, first_pep = uses[0] if uses else (None, None)
    t.num("withdrawn.first_use_date", first_date)
    t.num("withdrawn.first_use_pep", first_pep)
    listed = config.WITHDRAWN_STATUS_DATE.isoformat()
    before_listing = sorted({n for d, n in uses if d < listed})
    t.num("withdrawn.peps_withdrawn_before_pep1_listing", len(before_listing))
    r_first = log.rule(
        "analysis_withdrawn_before_pep1_listing",
        "analysis",
        "info",
        "PEPs",
        f"PEPs that entered Withdrawn before PEP 1 listed the status ({listed}, commit "
        "7eb1a2d8): the status was in use before it was documented",
    )
    for n in before_listing:
        r_first.add(f"PEP {n:04d}", f"first Withdrawn {min(d for d, m in uses if m == n)}")
    r_early = log.rule(
        "analysis_rejected_before_first_withdrawn_use",
        "analysis",
        "flagged",
        "PEPs",
        f"Rejected PEPs decided before the first use of Withdrawn in the status histories "
        f"({first_date}); some may be author withdrawals recorded as rejections",
    )
    rejected_before_listing = 0
    for p in peps:
        if p["status"] != "Rejected" or not p["decision_date"]:
            continue
        if first_date and p["decision_date"] < first_date:
            r_early.add(f"PEP {p['number']:04d}", f"decision commit {p['decision_date']}")
        if p["decision_date"] < listed:
            rejected_before_listing += 1
    t.num("withdrawn.rejected_before_first_use", r_early.affected)
    t.num("withdrawn.rejected_before_pep1_listing", rejected_before_listing)


# ============================================================================ time


def _time(t: Tables, peps: list[dict[str, Any]], log: CleaningLog) -> None:  # noqa: PLR0912, PLR0915 - one pass, many measures
    r_no_dec = log.rule(
        "time_open_excluded",
        "analysis",
        "excluded",
        "PEPs",
        "Draft PEPs (no decision yet) excluded from time-to-decision",
    )
    r_at_add = log.rule(
        "time_decision_at_first_commit_excluded",
        "analysis",
        "excluded",
        "PEPs",
        "Non-draft PEPs whose status was already final in the first committed version; the "
        "commit history cannot show when the decision happened, so they are excluded from "
        "commit-based time-to-decision (kept in counts)",
    )
    r_negative = log.rule(
        "time_negative_excluded",
        "analysis",
        "excluded",
        "PEPs",
        "Decision commit dated before the Created header; excluded from created->decision",
    )
    r_bulk_fb = log.rule(
        "time_first_commit_fallback",
        "analysis",
        "fallback",
        "PEPs",
        "First-commit date from a bulk commit replaced by the Created date in "
        "first-commit->decision",
    )
    r_created_late = log.rule(
        "dates_created_after_first_commit",
        "dates",
        "flagged",
        "PEPs",
        "Created header later than the first commit of the file (header date reset when "
        "a PEP was rewritten or renumbered)",
    )
    r_created_early = log.rule(
        "dates_first_commit_over_30d_after_created",
        "dates",
        "flagged",
        "PEPs",
        "First commit more than 30 days after the Created date (PEP drafted elsewhere "
        "before reaching the repository)",
    )

    r_res_before = log.rule(
        "dates_resolution_before_created",
        "dates",
        "excluded",
        "PEPs",
        "Resolution date earlier than the Created date (typo in the source); excluded from "
        "created->resolution and resolution-vs-commit",
    )
    r_relabel = log.rule(
        "time_active_to_final_relabel_excluded",
        "analysis",
        "excluded",
        "PEPs",
        "Final PEPs whose final status run was entered from Active (housekeeping relabel of "
        "a living document); excluded from every time-to-decision measure and era time "
        "column, kept in outcome counts",
    )
    r_batch = log.rule(
        "time_batch_status_commits",
        "history",
        "flagged",
        "commits",
        f"Commits that set the final status of >= {config.BATCH_DECISION_THRESHOLD} PEPs at "
        "once (housekeeping sweeps or joint votes); their PEPs are dropped in the "
        "'created_to_decision_no_batch' sensitivity measure",
    )
    per_commit = Counter(
        p["decision_commit"]
        for p in peps
        if p["status"] != "Draft" and p["decision_commit"] and not p["decision_at_first_commit"]
    )
    batch = {c for c, k in per_commit.items() if k >= config.BATCH_DECISION_THRESHOLD}
    for p in sorted(peps, key=lambda q: (q["decision_date"] or "", q["decision_commit"] or "")):
        sha = p["decision_commit"]
        if sha in batch and not any(r[0] == sha for r in r_batch.records):
            r_batch.add(
                sha, f"{p['decision_date']}, {per_commit[sha]} PEPs: {p['decision_subject']}"
            )
    t.num("time.batch_commits.peps", sum(per_commit[c] for c in batch))

    r_pre_process = log.rule(
        "dates_created_before_pep_process",
        "dates",
        "flagged",
        "PEPs",
        "Created date before the PEP repository's first commit (2000-07-13): documents "
        "written before the PEP process and later adopted as PEPs; kept, but they lengthen "
        "created->decision",
    )
    for p in peps:
        if p["created"] and p["created"] < "2000-07-13":
            r_pre_process.add(f"PEP {p['number']:04d}", f"Created {p['created']}")

    measures: dict[str, dict[str, list[int]]] = {
        "created_to_decision": defaultdict(list),
        "created_to_decision_no_batch": defaultdict(list),
        "created_to_decision_standards_track": defaultdict(list),
        "first_commit_to_decision": defaultdict(list),
        "created_to_resolution": defaultdict(list),
    }
    gaps: list[int] = []
    res_vs_commit: list[int] = []
    for p in peps:
        label = f"PEP {p['number']:04d}"
        created, first = _date(p["created"]), _date(p["first_commit_date"])
        gap = _days(created, first)
        if gap is not None:
            gaps.append(gap)
            if gap < 0:
                r_created_late.add(
                    label, f"Created {p['created']}, first commit {p['first_commit_date']}"
                )
            elif gap > 30:
                r_created_early.add(label, f"{gap} days")
        if p["status"] == "Draft":
            r_no_dec.add(label)
            continue
        group = outcome_group(p["status"])
        decision = _date(p["decision_date"])
        resolution = _date(p["resolution_date"])
        if resolution and created and resolution < created:
            # Source typo (e.g. a wrong year); unusable for both resolution measures.
            r_res_before.add(label, f"Resolution {p['resolution_date']}, Created {p['created']}")
            resolution = None
        if resolution and created:
            measures["created_to_resolution"][group].append((resolution - created).days)
        if resolution and decision:
            res_vs_commit.append((decision - resolution).days)
        if p["decision_at_first_commit"]:
            r_at_add.add(label, p["status"])
            continue
        if p["relabelled_from_active"]:
            r_relabel.add(label, f"{p['status']} on {p['decision_date']}")
            continue
        if p["first_commit_bulk"]:
            r_bulk_fb.add(label)
            first = created
        d_created = _days(created, decision)
        if d_created is None or d_created < 0:
            r_negative.add(label, f"Created {p['created']}, decision commit {p['decision_date']}")
        else:
            measures["created_to_decision"][group].append(d_created)
            if p["type"] == "Standards Track":
                measures["created_to_decision_standards_track"][group].append(d_created)
            if p["decision_commit"] not in batch:
                measures["created_to_decision_no_batch"][group].append(d_created)
        d_first = _days(first, decision)
        if d_first is not None and d_first >= 0:
            measures["first_commit_to_decision"][group].append(d_first)

    rows = []
    for measure, groups in measures.items():
        for g in [*GROUP_ORDER, "All decided"]:
            vals = (
                [v for k in ("Accepted/Final", "Rejected", "Withdrawn") for v in groups[k]]
                if g == "All decided"
                else groups[g]
            )
            s = stats.summary(vals)
            key = f"time.{measure}.{g.replace('/', '_').replace(' ', '_')}"
            for k in ("n", "median", "q1", "q3"):
                t.num(f"{key}.{k}", stats.rnd(s[k]))
            if s["median"] is not None:
                t.num(f"{key}.median_years", stats.rnd(s["median"] / 365.25, 2))
            rows.append(
                [
                    measure,
                    g,
                    s["n"],
                    stats.rnd(s["median"]),
                    stats.rnd(s["q1"]),
                    stats.rnd(s["q3"]),
                    stats.rnd(s["iqr"]),
                    stats.rnd(s["max"]),
                ]
            )
    t.table(
        "time_to_decision",
        ["Measure", "Outcome", "n", "Median days", "Q1", "Q3", "IQR", "Max"],
        rows,
    )
    # Raw values for the chart.
    t.series["time_created_to_decision"] = {
        g: sorted(measures["created_to_decision"][g]) for g in GROUP_ORDER
    }

    s = stats.summary(gaps)
    t.num("time.created_to_first_commit.n", s["n"])
    t.num("time.created_to_first_commit.median", stats.rnd(s["median"]))
    t.num("time.created_to_first_commit.q1", stats.rnd(s["q1"]))
    t.num("time.created_to_first_commit.q3", stats.rnd(s["q3"]))
    t.num("time.created_to_first_commit.within_7d", sum(1 for g in gaps if 0 <= g <= 7))
    s = stats.summary(res_vs_commit)
    t.num("time.resolution_vs_commit.n", s["n"])
    t.num("time.resolution_vs_commit.median", stats.rnd(s["median"]))
    t.num("time.resolution_vs_commit.q1", stats.rnd(s["q1"]))
    t.num("time.resolution_vs_commit.q3", stats.rnd(s["q3"]))
    t.num("time.resolution_vs_commit.within_7d", sum(1 for g in res_vs_commit if abs(g) <= 7))

    # Accepted -> Final lag for Final PEPs (implementation/release lag).
    lags = [
        _days(_date(p["decision_date"]), _date(p["final_date"]))
        for p in peps
        if p["status"] == "Final"
        and p["final_date"]
        and not p["decision_at_first_commit"]
        and not p["relabelled_from_active"]
    ]
    lags = [x for x in lags if x is not None]
    s = stats.summary(lags)
    t.num("time.accepted_to_final.n", s["n"])
    t.num("time.accepted_to_final.median", stats.rnd(s["median"]))
    t.num("time.accepted_to_final.same_commit", sum(1 for x in lags if x == 0))


# ============================================================================ participation


@dataclass
class People:
    """Resolved people per PEP (canonical ids only; names stay in memory)."""

    authors: dict[int, list[str]]
    sponsors: dict[int, list[str]]
    delegates: dict[int, list[str]]
    first_year: dict[str, int]
    first_pep: dict[str, int]  # person -> number of their first PEP (by Created, then number)
    debut: dict[int, bool]  # PEP -> at least one author's first PEP
    author_spellings: int = 0  # distinct written author names before merging


def _people(peps: list[dict[str, Any]], log: CleaningLog) -> People:  # noqa: PLR0912, PLR0915
    r_email = log.rule(
        "people_email_removed",
        "people",
        "normalised",
        "header entries",
        "Author/Sponsor/Delegate entries written with an address ('Name <email>' or "
        "'email (Name)'); the address is used only to merge aliases and never written to "
        "any output. Records give the count per header",
    )
    r_email_name = log.rule(
        "people_old_style_email_name",
        "people",
        "normalised",
        "header entries",
        "Entries in the old 'email (Name)' form (all people headers)",
    )
    r_obfuscated = log.rule(
        "people_obfuscated_email",
        "people",
        "normalised",
        "header entries",
        "Entries with an obfuscated address such as '<name at example. com>'; de-obfuscated "
        "for alias matching only. Records give the count per header",
    )
    r_email_only = log.rule(
        "people_email_only",
        "people",
        "flagged",
        "header entries",
        "Entries giving only an e-mail address; matched to a named entry with the same "
        "address when possible (all people headers)",
    )
    r_multi = log.rule(
        "people_multiple_authors",
        "people",
        "normalised",
        "PEPs",
        "Author headers naming several people (split on commas, semicolons or 'and' "
        "between e-mail entries; continuation lines unfolded)",
    )
    r_sep = log.rule(
        "people_separators",
        "people",
        "info",
        "separators",
        "Separators and trailers seen when splitting people headers",
    )
    r_group = log.rule(
        "people_group_author_excluded",
        "people",
        "excluded",
        "author entries",
        "Author entries naming a group rather than a person; excluded from person counts",
    )
    r_nfc = log.rule(
        "people_unicode_normalised",
        "people",
        "normalised",
        "author entries",
        "Names changed by Unicode NFC normalisation (composed accents)",
    )
    r_alias = log.rule(
        "people_spellings_merged",
        "people",
        "normalised",
        "spellings",
        "Distinct written names (all people headers) folded into another spelling of the "
        "same person: same name after removing accents, case and punctuation spacing, or "
        "same e-mail address. Affected = distinct spellings - distinct people",
    )
    r_no_author = log.rule(
        "people_no_person_author",
        "people",
        "flagged",
        "PEPs",
        "PEPs whose Author header names no individual person",
    )
    resolver = normalise.AliasResolver()
    parsed: dict[tuple[int, str], list[normalise.Person]] = {}
    sep_counts: Counter[str] = Counter()
    fields = {"author": "author_raw", "sponsor": "sponsor_raw"}
    fields |= {"bdfl": "bdfl_delegate_raw", "pep": "pep_delegate_raw"}
    role_names = {"author": "Author", "sponsor": "Sponsor", "bdfl": "BDFL-Delegate"}
    role_names["pep"] = "PEP-Delegate"
    per_role: dict[str, Counter[str]] = defaultdict(Counter)
    for p in peps:
        label = f"PEP {p['number']:04d}"
        for role, attr in fields.items():
            entries, seps = normalise.split_people(p[attr])
            sep_counts.update(seps)
            people = []
            for e in entries:
                person = normalise.parse_person(e)
                if person.email:
                    per_role["email"][role] += 1
                if person.form == "email_name":
                    r_email_name.add(label, role_names[role])
                if person.form == "name_obfuscated_email":
                    per_role["obfuscated"][role] += 1
                if person.form == "email_only":
                    r_email_only.add(label, role_names[role])
                if unicodedata.normalize("NFC", e) != e:
                    r_nfc.add(label, f"{role_names[role]}: {person.name}")
                if normalise.is_group_author(person):
                    if role == "author":
                        r_group.add(label, person.name)
                    continue
                resolver.add(person)
                people.append(person)
            parsed[(p["number"], role)] = people
            if role == "author" and len(entries) > 1:
                r_multi.add(label, f"{len(entries)} entries")
            if role == "author" and not people:
                r_no_author.add(label, p["author_raw"] or "")
    for sep, count in sorted(sep_counts.items()):
        r_sep.add(sep, f"{count} times", count=count)
    for rule, kind in ((r_email, "email"), (r_obfuscated, "obfuscated")):
        for role in fields:
            if per_role[kind][role]:
                rule.add(
                    role_names[role], f"{per_role[kind][role]} entries", count=per_role[kind][role]
                )

    # Every distinct written name folded into another one is counted, so the log explains
    # the step from raw spellings to people.
    spellings: dict[str, set[str]] = defaultdict(set)
    name_keys: dict[str, set[str]] = defaultdict(set)
    author_spellings: set[str] = set()
    for (_number, role), people_list in parsed.items():
        for person in people_list:
            cid = resolver.canonical(person)
            spellings[cid].add(person.name)
            name_keys[cid].add(person.key)
            if role == "author":
                author_spellings.add(person.name)
    for cid in sorted(spellings):
        names = sorted(spellings[cid])
        if len(names) > 1:
            reason = "same e-mail" if len(name_keys[cid]) > 1 else "same folded name"
            r_alias.add(" = ".join(names), reason, count=len(names) - 1)

    def ids(number: int, *roles: str) -> list[str]:
        out: list[str] = []
        for role in roles:
            for person in parsed[(number, role)]:
                cid = resolver.canonical(person)
                if cid not in out:
                    out.append(cid)
        return out

    authors = {p["number"]: ids(p["number"], "author") for p in peps}
    sponsors = {p["number"]: ids(p["number"], "sponsor") for p in peps}
    delegates = {p["number"]: ids(p["number"], "bdfl", "pep") for p in peps}
    first_year: dict[str, int] = {}
    first_pep: dict[str, int] = {}
    for p in sorted(peps, key=lambda q: (q["created"] or "9999", q["number"])):
        if not p["created"]:
            continue
        for a in authors[p["number"]]:
            first_year.setdefault(a, int(p["created"][:4]))
            first_pep.setdefault(a, p["number"])
    debut = {
        p["number"]: any(first_pep.get(a) == p["number"] for a in authors[p["number"]])
        for p in peps
    }
    return People(authors, sponsors, delegates, first_year, first_pep, debut, len(author_spellings))


def _concentration(
    t: Tables, prefix: str, author_counts: Counter[str], n_peps: int, peps_by: dict[str, set[int]]
) -> list[Any]:
    counts = list(author_counts.values())
    row: list[Any] = [len(author_counts), n_peps, sum(counts)]
    t.num(f"{prefix}.people", len(author_counts))
    t.num(f"{prefix}.peps", n_peps)
    t.num(f"{prefix}.credits", sum(counts))
    ranked = sorted(author_counts, key=lambda a: (-author_counts[a], a))
    for n in config.TOP_N:
        share = stats.top_share(counts, n)
        t.num(
            f"{prefix}.top{n}_credit_share_pct",
            stats.rnd(100 * share) if share is not None else None,
        )
        top = set(ranked[:n])
        covered = {num for a in top for num in peps_by[a]}
        t.num(f"{prefix}.top{n}_pep_coverage_pct", stats.pct(len(covered), n_peps))
        row += [
            stats.rnd(100 * share) if share is not None else None,
            stats.pct(len(covered), n_peps),
        ]
    g, h = stats.gini(counts), stats.hhi(counts)
    t.num(f"{prefix}.gini", stats.rnd(g, 3))
    t.num(f"{prefix}.hhi", stats.rnd(h, 4))
    single = sum(1 for c in counts if c == 1)
    t.num(f"{prefix}.single_pep_people", single)
    t.num(f"{prefix}.single_pep_people_pct", stats.pct(single, len(counts)))
    row += [stats.rnd(g, 3), stats.pct(single, len(counts))]
    return row


def _participation(t: Tables, peps: list[dict[str, Any]], log: CleaningLog) -> People:
    people = _people(peps, log)
    t.num("participation.authors.raw_spellings", people.author_spellings)
    author_counts: Counter[str] = Counter()
    peps_by: dict[str, set[int]] = defaultdict(set)
    for num, ids in people.authors.items():
        for a in ids:
            author_counts[a] += 1
            peps_by[a].add(num)
    n_with_author = sum(1 for ids in people.authors.values() if ids)
    header = ["Population", "People", "PEPs", "Author credits"]
    for n in config.TOP_N:
        header += [f"Top-{n} credit %", f"PEPs with a top-{n} author %"]
    header += ["Gini", "People with 1 PEP %"]
    rows = [
        [
            "Authors, all PEPs",
            *_concentration(t, "participation.authors", author_counts, n_with_author, peps_by),
        ]
    ]

    for role, mapping in (("sponsors", people.sponsors), ("delegates", people.delegates)):
        c: Counter[str] = Counter()
        pb: dict[str, set[int]] = defaultdict(set)
        for num, ids in mapping.items():
            for a in ids:
                c[a] += 1
                pb[a].add(num)
        n_peps = sum(1 for ids in mapping.values() if ids)
        rows.append(
            [
                f"{role.capitalize()} (PEPs naming one)",
                *_concentration(t, f"participation.{role}", c, n_peps, pb),
            ]
        )
    t.table("concentration", header, rows)

    # Distribution of PEPs per author (no names: only how many people are in each bucket).
    buckets = [("1", 1, 1), ("2", 2, 2), ("3-5", 3, 5), ("6-10", 6, 10), ("11+", 11, 10**9)]
    rows = []
    for label, lo, hi in buckets:
        k = sum(1 for v in author_counts.values() if lo <= v <= hi)
        rows.append([label, k, stats.pct(k, len(author_counts))])
        t.num(f"participation.authors.bucket.{label}", k)
    t.table("peps_per_author", ["PEPs authored", "People", "% of people"], rows)

    sizes = [len(ids) for ids in people.authors.values() if ids]
    t.num("participation.authors.mean_per_pep", stats.rnd(sum(sizes) / len(sizes), 2))
    t.num("participation.authors.multi_author_peps", sum(1 for s in sizes if s > 1))
    t.num(
        "participation.authors.multi_author_pct",
        stats.pct(sum(1 for s in sizes if s > 1), len(sizes)),
    )
    # Lorenz curve data for the chart.
    t.series["author_credits"] = sorted(author_counts.values())
    return people


# ============================================================================ by year


def _by_year(t: Tables, peps: list[dict[str, Any]], people: People) -> None:
    years = sorted({int(p["created"][:4]) for p in peps if p["created"]})
    created: Counter[int] = Counter()
    cohort: dict[int, Counter[str]] = defaultdict(Counter)
    decided: dict[int, Counter[str]] = defaultdict(Counter)
    for p in peps:
        if p["created"]:
            y = int(p["created"][:4])
            created[y] += 1
            cohort[y][outcome_group(p["status"])] += 1
        # Same population as the era outcome columns: every decided PEP, dated by its
        # decision commit (the first commit if the status was set there).
        if p["status"] != "Draft" and p["decision_date"]:
            decided[int(p["decision_date"][:4])][outcome_group(p["status"])] += 1
    new_authors = Counter(people.first_year.values())
    active_authors: dict[int, set[str]] = defaultdict(set)
    debuts: Counter[int] = Counter()
    for p in peps:
        if p["created"]:
            active_authors[int(p["created"][:4])].update(people.authors[p["number"]])
            debuts[int(p["created"][:4])] += people.debut[p["number"]]
    last = max([*years, *decided])
    all_years = list(range(min(years), last + 1))
    groups = [*GROUP_ORDER, "Draft"]
    rows = []
    for y in all_years:
        c = cohort[y]
        decided_n = sum(c[g] for g in ("Accepted/Final", "Rejected", "Withdrawn"))
        rows.append(
            [
                y,
                created[y],
                *(c[g] for g in groups),
                stats.pct(c["Rejected"] + c["Withdrawn"], decided_n),
                len(active_authors[y]),
                new_authors[y],
                debuts[y],
                stats.pct(debuts[y], created[y]),
                sum(decided[y][g] for g in ("Accepted/Final", "Rejected", "Withdrawn")),
                decided[y]["Accepted/Final"],
                decided[y]["Rejected"],
                decided[y]["Withdrawn"],
            ]
        )
        t.num(f"by_year.{y}.created", created[y])
        t.num(f"by_year.{y}.new_authors", new_authors[y])
    t.table(
        "by_year",
        [
            "Year",
            "PEPs created",
            *(f"cohort {g}" for g in groups),
            "cohort no %",
            "Active authors",
            "New authors",
            "Debut PEPs",
            "Debut PEPs %",
            "Decisions (commit year)",
            "Accepted/Final decided",
            "Rejected decided",
            "Withdrawn decided",
        ],
        rows,
    )
    peak = max(all_years, key=lambda y: (created[y], -y))
    t.num("by_year.peak_created_year", peak)
    t.num("by_year.peak_created_count", created[peak])
    t.num("by_year.first_year", min(years))
    t.num("by_year.last_year", last)


# ============================================================================ eras


def _venues(p: dict[str, Any]) -> set[str]:
    """Discussion venues referenced by a PEP's Discussions-To, Post-History, Resolution."""
    found: set[str] = set()
    for attr in ("discussions_to", "post_history_raw", "resolution_raw"):
        found |= _host_class(p[attr])
    return found


def _cohort_metrics(cohort: list[dict[str, Any]], people: People) -> dict[str, Any]:
    """Metrics for a group of PEPs selected by Created date (a creation cohort)."""
    n = len(cohort)
    counts = Counter(p["status"] for p in cohort)
    yes = sum(counts[s] for s in YES)
    no = counts["Rejected"] + counts["Withdrawn"]
    decided = yes + no
    open_n = counts["Draft"] + counts["Deferred"]
    authors: set[str] = set()
    author_counts: Counter[str] = Counter()
    for p in cohort:
        authors.update(people.authors[p["number"]])
        author_counts.update(people.authors[p["number"]])
    # A PEP is a debut if at least one of its authors has no earlier PEP (by Created date,
    # ties broken by PEP number). Defined per PEP, so it does not depend on the grouping.
    debut_peps = [p for p in cohort if people.debut[p["number"]]]
    debuts = len(debut_peps)
    new_authors = sum(1 for a in authors if people.first_pep[a] in {p["number"] for p in cohort})
    sizes = [len(people.authors[p["number"]]) for p in cohort if people.authors[p["number"]]]
    venues: Counter[str] = Counter()
    for p in cohort:
        venues.update(_venues(p))
    top5 = stats.top_share(list(author_counts.values()), 5)
    return {
        "peps": n,
        "decided": decided,
        "yes": yes,
        "rejected": counts["Rejected"],
        "withdrawn": counts["Withdrawn"],
        "open": open_n,
        "open_pct": stats.pct(open_n, n),
        "no_pct": stats.pct(no, decided),
        # Right-censoring bounds: if every open (Draft/Deferred) PEP ended as yes / as no.
        "no_pct_if_open_all_yes": stats.pct(no, decided + open_n),
        "no_pct_if_open_all_no": stats.pct(no + open_n, decided + open_n),
        "authors": len(authors),
        "new_authors": new_authors,
        "debut_peps": debuts,
        "debut_peps_pct": stats.pct(debuts, n),
        # Sponsor share among debut PEPs only (at least one first-time author).
        "debut_sponsor_pct": stats.pct(
            sum(1 for p in debut_peps if people.sponsors[p["number"]]), debuts
        ),
        "mean_authors_per_pep": stats.rnd(sum(sizes) / len(sizes), 2) if sizes else None,
        "top5_credit_share_pct": stats.rnd(100 * top5) if top5 is not None else None,
        "gini": stats.rnd(stats.gini(list(author_counts.values())), 3),
        "sponsor_pct": stats.pct(sum(1 for p in cohort if people.sponsors[p["number"]]), n),
        "delegate_pct": stats.pct(sum(1 for p in cohort if people.delegates[p["number"]]), n),
        "discussions_to_pct": stats.pct(sum(1 for p in cohort if p["discussions_to"]), n),
        "discourse_pct": stats.pct(venues["discourse"], n),
        "mailing_list_pct": stats.pct(venues["mailing_list"], n),
    }


def _split_table(
    t: Tables,
    name: str,
    peps: list[dict[str, Any]],
    people: People,
    parts: list[tuple[str, dt.date | None, dt.date | None]],
) -> None:
    """Cohort metrics for consecutive Created-date intervals [start, end)."""
    rows = []
    header: list[str] = []
    for part_id, start, end in parts:
        cohort = [
            p
            for p in peps
            if p["created"]
            and (start is None or _date(p["created"]) >= start)
            and (end is None or _date(p["created"]) < end)
        ]
        vals = _cohort_metrics(cohort, people)
        for key, value in vals.items():
            t.num(f"{name}.{part_id}.{key}", value)
        rows.append([part_id, start.isoformat() if start else "", *vals.values()])
        header = ["Group (by Created)", "From", *vals.keys()]
    t.table(name, header, rows)


def timed(p: dict[str, Any]) -> bool:
    """Whether a PEP's decision commit can be used as a decision date (see cleaning log)."""
    return (
        p["status"] != "Draft"
        and p["decision_date"] is not None
        and not p["decision_at_first_commit"]
        and not p["relabelled_from_active"]
    )


def _eras(t: Tables, peps: list[dict[str, Any]], people: People, log: CleaningLog) -> None:
    bounds = era_bounds()
    t.table(
        "eras",
        ["Era", "Label", "From (inclusive)", "To (exclusive)"],
        [
            [e, label, s.isoformat() if s else "", x.isoformat() if x else ""]
            for e, label, s, x in bounds
        ],
    )
    r_gov = log.rule(
        "analysis_governance_vote_peps",
        "analysis",
        "flagged",
        "PEPs",
        "Governance-model PEPs decided together by the December 2018 core-developer vote "
        "(PEP 8001); reported separately ('excluding governance vote' columns)",
    )
    for p in peps:
        if p["number"] in config.GOVERNANCE_VOTE_PEPS:
            r_gov.add(f"PEP {p['number']:04d}", f"{p['status']}, decided {p['decision_date']}")
    r_small = log.rule(
        "analysis_small_era_counts_only",
        "analysis",
        "flagged",
        "eras",
        f"Eras with fewer than {config.MIN_DECISIONS_FOR_RATES} decisions: only counts are "
        "reported, rates and medians are left blank (anecdotal)",
    )

    # Primary split: decisions grouped by the era of the decision commit. Outcome columns
    # count every decided PEP (also those decided in their first commit, dated by that
    # commit); time columns use only PEPs whose decision commit is a real decision (`timed`).
    rows = []
    header: list[str] = []
    for eid, _label, _start, _end in bounds:
        dec = [
            p
            for p in peps
            if outcome_group(p["status"]) in ("Accepted/Final", "Rejected", "Withdrawn")
            and era_of(_date(p["decision_date"])) == eid
        ]
        ordinary = [p for p in dec if p["number"] not in config.GOVERNANCE_VOTE_PEPS]
        c = Counter(outcome_group(p["status"]) for p in dec)
        co = Counter(outcome_group(p["status"]) for p in ordinary)
        small = len(dec) < config.MIN_DECISIONS_FOR_RATES
        if small:
            r_small.add(eid, f"{len(dec)} decisions")

        def rate(part: int, whole: int, *, small: bool = small) -> float | None:
            return None if small else stats.pct(part, whole)

        vals: dict[str, Any] = {
            "decisions": len(dec),
            "accepted_final": c["Accepted/Final"],
            "rejected": c["Rejected"],
            "withdrawn": c["Withdrawn"],
            "governance_vote": len(dec) - len(ordinary),
            "active_relabels": sum(1 for p in dec if p["relabelled_from_active"]),
            "no_pct": rate(c["Rejected"] + c["Withdrawn"], len(dec)),
            "rejected_pct": rate(c["Rejected"], len(dec)),
            "withdrawn_pct": rate(c["Withdrawn"], len(dec)),
            "no_pct_excl_governance_vote": rate(co["Rejected"] + co["Withdrawn"], len(ordinary)),
            "with_delegate_pct": rate(
                sum(1 for p in dec if people.delegates[p["number"]]), len(dec)
            ),
            # Decided PEPs naming no PEP-/BDFL-Delegate (decided by the BDFL or the
            # council, or the header was not filled in).
            "no_delegate_pct": rate(
                sum(1 for p in dec if not people.delegates[p["number"]]), len(dec)
            ),
        }
        for g in ("Accepted/Final", "Rejected", "Withdrawn"):
            days = [
                d
                for p in dec
                if outcome_group(p["status"]) == g
                and timed(p)
                and (d := _days(_date(p["created"]), _date(p["decision_date"]))) is not None
                and d >= 0
            ]
            summ = stats.summary(days)
            gk = g.replace("/", "_")
            vals[f"time_{gk}_n"] = summ["n"]
            for k in ("median", "q1", "q3"):
                vals[f"time_{gk}_{k}" + ("_days" if k == "median" else "")] = (
                    None if small else stats.rnd(summ[k])
                )
        for key, value in vals.items():
            t.num(f"era_decisions.{eid}.{key}", value)
        rows.append([eid, *vals.values()])
        header = ["Era (by decision commit)", *vals.keys()]
        if eid == "steering_council":
            _backlog(t, dec)
    t.table("eras_by_decision", header, rows)

    # Secondary: creation cohorts in the same eras (shows how many are still open).
    _split_table(t, "eras_by_created", peps, people, [(e, s, x) for e, _l, s, x in bounds])
    # Participation split at the sponsor rule.
    _split_table(
        t,
        "sponsor_rule_split",
        peps,
        people,
        [
            ("before_sponsor_rule", None, config.SPONSOR_RULE_DATE),
            ("after_sponsor_rule", config.SPONSOR_RULE_DATE, None),
        ],
    )
    # Discussion-venue split.
    _split_table(
        t,
        "venue_split",
        peps,
        people,
        [
            ("before_discussions_to_required", None, config.DISCUSSIONS_TO_REQUIRED_DATE),
            (
                "discussions_to_required",
                config.DISCUSSIONS_TO_REQUIRED_DATE,
                config.DISCOURSE_DATE,
            ),
            ("discourse_official", config.DISCOURSE_DATE, None),
        ],
    )
    _venue_by_year(t, peps)


def _delegate_by_period(
    t: Tables, peps: list[dict[str, Any]], people: People, log: CleaningLog
) -> None:
    """Delegate shares with the BDFL era split at the introduction of the delegate header.

    Before DELEGATE_HEADER_DATE no PEP could name a delegate in its header, so a low share
    there measures the header's absence, not how decisions were made.
    """
    bdfl_end = config.PROCESS_CHANGES[0][1]
    sc_start = config.PROCESS_CHANGES[1][1]
    periods: list[tuple[str, dt.date | None, dt.date | None]] = [
        ("bdfl_before_delegate_header", None, config.DELEGATE_HEADER_DATE),
        ("bdfl_after_delegate_header", config.DELEGATE_HEADER_DATE, bdfl_end),
        ("interregnum", bdfl_end, sc_start),
        ("steering_council", sc_start, None),
    ]
    r_period = log.rule(
        "analysis_delegate_header_split",
        "analysis",
        "info",
        "decisions",
        f"Decisions grouped by period for delegate shares; the BDFL era is split at "
        f"{config.DELEGATE_HEADER_DATE}, when the BDFL-Delegate header was first used "
        "(PEP 1 change fcbc01ee)",
    )
    rows = []
    for pid, start, end in periods:
        dec = [
            p
            for p in peps
            if outcome_group(p["status"]) in ("Accepted/Final", "Rejected", "Withdrawn")
            and p["decision_date"]
            and (start is None or _date(p["decision_date"]) >= start)
            and (end is None or _date(p["decision_date"]) < end)
        ]
        with_delegate = sum(1 for p in dec if people.delegates[p["number"]])
        small = len(dec) < config.MIN_DECISIONS_FOR_RATES
        pct = None if small else stats.pct(with_delegate, len(dec))
        no_pct = None if small else stats.pct(len(dec) - with_delegate, len(dec))
        key = f"delegate_by_period.{pid}"
        t.num(f"{key}.decisions", len(dec))
        t.num(f"{key}.with_delegate", with_delegate)
        t.num(f"{key}.with_delegate_pct", pct)
        t.num(f"{key}.no_delegate_pct", no_pct)
        r_period.add(pid, f"{len(dec)} decisions, {with_delegate} with a delegate", count=len(dec))
        rows.append(
            [
                pid,
                start.isoformat() if start else "",
                end.isoformat() if end else "",
                len(dec),
                with_delegate,
                pct,
                no_pct,
            ]
        )
    t.table(
        "delegate_by_period",
        [
            "Period (by decision commit)",
            "From",
            "To (exclusive)",
            "Decisions",
            "With delegate",
            "With delegate %",
            "No delegate %",
        ],
        rows,
    )


def _backlog(t: Tables, dec: list[dict[str, Any]]) -> None:
    """Steering Council-era decisions on PEPs created in the BDFL era, by outcome."""
    bdfl_end = config.PROCESS_CHANGES[0][1]
    old = [p for p in dec if p["created"] and _date(p["created"]) < bdfl_end]
    key = "era_decisions.steering_council.created_in_bdfl_era"
    t.num(f"{key}.decisions", len(old))
    t.num(f"{key}.pct", stats.pct(len(old), len(dec)))
    for g in ("Accepted/Final", "Rejected", "Withdrawn"):
        gk = g.replace("/", "_")
        in_group = [p for p in dec if outcome_group(p["status"]) == g]
        old_g = [p for p in old if outcome_group(p["status"]) == g]
        t.num(f"{key}.{gk}", len(old_g))
        t.num(f"{key}.{gk}_pct", stats.pct(len(old_g), len(in_group)))


def _open_ages(t: Tables, peps: list[dict[str, Any]], pinned_date: dt.date) -> None:
    """Age at the pinned commit date (pinned date - Created) of PEPs still Draft/Deferred."""
    rows = []
    for status in ("Draft", "Deferred"):
        ages = [
            (pinned_date - _date(p["created"])).days
            for p in peps
            if p["status"] == status and p["created"]
        ]
        s = stats.summary(ages)
        for k in ("n", "median", "q1", "q3"):
            t.num(f"open.age_days.{status}.{k}", stats.rnd(s[k]))
        if s["median"] is not None:
            t.num(f"open.age_days.{status}.median_years", stats.rnd(s["median"] / 365.25, 2))
        rows.append(
            [status, s["n"], stats.rnd(s["median"]), stats.rnd(s["q1"]), stats.rnd(s["q3"])]
        )
    t.table("open_ages", ["Status", "n", "Median age (days)", "Q1", "Q3"], rows)


def _spot_checks(t: Tables, records: list[dict[str, Any]], people: People) -> None:
    """Pipeline-side values for the PEPs checked by hand (config.SPOT_CHECK_PEPS)."""
    by_number = {r["number"]: r for r in records}
    rows = []
    for number in config.SPOT_CHECK_PEPS:
        r = by_number.get(number)
        if r is None:
            rows.append([number, "not in snapshot", *[""] * 9])
            continue
        flags = [
            name
            for name, on in (
                ("first commit bulk", r["first_commit_bulk"]),
                (
                    "decided at first commit",
                    r["decision_at_first_commit"] and r["status"] != "Draft",
                ),
                ("Active->Final relabel", r["relabelled_from_active"]),
                ("governance vote", number in config.GOVERNANCE_VOTE_PEPS),
            )
            if on
        ]
        decided = r["status"] != "Draft"
        rows.append(
            [
                number,
                r["status"],
                r["type"],
                r["created"],
                r["first_commit_date"],
                r["decision_date"] if decided else "",
                (r["decision_commit"] or "")[:8] if decided else "",
                (era_of(_date(r["decision_date"])) or "") if decided else "",
                r["final_date"] or "",
                len(people.authors.get(number, [])),
                "; ".join(flags),
            ]
        )
    t.table(
        "spot_checks",
        [
            "PEP",
            "Status",
            "Type",
            "Created",
            "First commit",
            "Decision commit date",
            "Decision commit",
            "Decision era",
            "Final since",
            "Authors",
            "Flags",
        ],
        rows,
    )


def _venue_by_year(t: Tables, peps: list[dict[str, Any]]) -> None:
    """Share of PEPs (by Created year) whose headers point to each discussion venue."""
    by_year: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for p in peps:
        if p["created"]:
            by_year[int(p["created"][:4])].append(p)
    rows = []
    for y in range(min(by_year), max(by_year) + 1):
        group = by_year.get(y, [])
        kinds = [_venues(p) for p in group]
        disc = sum(1 for k in kinds if "discourse" in k)
        mail = sum(1 for k in kinds if "mailing_list" in k)
        both = sum(1 for k in kinds if {"discourse", "mailing_list"} <= k)
        none = sum(1 for k in kinds if not k & {"discourse", "mailing_list"})
        rows.append(
            [
                y,
                len(group),
                disc,
                mail,
                both,
                none,
                stats.pct(disc, len(group)),
                stats.pct(mail, len(group)),
            ]
        )
        t.num(f"venue_by_year.{y}.discourse_pct", stats.pct(disc, len(group)))
        t.num(f"venue_by_year.{y}.mailing_list_pct", stats.pct(mail, len(group)))
    t.table(
        "venue_by_year",
        [
            "Year (Created)",
            "PEPs",
            "Discourse",
            "Mailing list",
            "Both",
            "Neither",
            "Discourse %",
            "Mailing list %",
        ],
        rows,
    )


# ============================================================================ git quirks


def _history_quirks(t: Tables, peps: list[dict[str, Any]], log: CleaningLog) -> None:
    r_dates = log.rule(
        "history_author_vs_committer_date",
        "history",
        "info",
        "PEPs",
        "Decision commits whose author date and committer date differ by more than one "
        "day (committer date is used: when the change reached the repository)",
    )
    for p in peps:
        d = _days(_date(p["decision_author_date"]), _date(p["decision_date"]))
        if d is not None and abs(d) > 1:
            r_dates.add(
                f"PEP {p['number']:04d}",
                f"author {p['decision_author_date']}, committer {p['decision_date']}",
            )
    commits = [p["n_commits"] for p in peps]
    s = stats.summary(commits)
    t.num("history.commits_per_pep.median", stats.rnd(s["median"]))
    t.num("history.commits_per_pep.max", stats.rnd(s["max"]))
    status_changes = [max(0, len(p["status_path"]) - 1) for p in peps]
    t.num("history.status_changes.median", stats.rnd(stats.summary(status_changes)["median"]))
    t.num(
        "history.status_changes.reversals", sum(1 for p in peps if _has_reversal(p["status_path"]))
    )


def _has_reversal(path: list[list[str]]) -> bool:
    """Return True if a status is left and later re-entered (Accepted->Draft->Accepted)."""
    seen: list[str] = [s for _, s in path]
    return any(seen[i] in seen[: i - 1] for i in range(2, len(seen)))
