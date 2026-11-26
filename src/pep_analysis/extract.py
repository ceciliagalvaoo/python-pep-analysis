"""Extract one record per PEP from the pinned commit: headers plus per-file git history.

Everything is read from git objects reachable from config.PEPS_COMMIT:
- the list of files: `git ls-tree -r <commit>`;
- current headers: blobs of that tree (`git cat-file --batch`, equivalent to `git show`);
- history: one `git log <commit> --raw -M` over the whole repository, from which each PEP's
  lineage is rebuilt (following renames such as pep-0008.txt -> pep-0008.rst ->
  peps/pep-0008.rst), and the header of every historic version of the file.
"""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, field
from typing import TYPE_CHECKING

from pep_analysis import config, gitio, headers, normalise
from pep_analysis.cleaning import CleaningLog

if TYPE_CHECKING:
    from pathlib import Path

# A PEP document anywhere in the history: pep-NNNN.txt / .rst at the root (before 2023)
# or under peps/ (after the 2023 move).
PEP_PATH = re.compile(r"^(?:peps/)?pep-(\d{4})\.(txt|rst)$")
# Header fields kept in the record (lower-case name -> record attribute).
KEPT_FIELDS = {
    "title": "title",
    "author": "author_raw",
    "sponsor": "sponsor_raw",
    "bdfl-delegate": "bdfl_delegate_raw",
    "pep-delegate": "pep_delegate_raw",
    "status": "status_raw",
    "type": "type_raw",
    "topic": "topic",
    "created": "created_raw",
    "python-version": "python_version",
    "post-history": "post_history_raw",
    "resolution": "resolution_raw",
    "discussions-to": "discussions_to",
    "superseded-by": "superseded_by",
    "replaces": "replaces",
}
# Groups of statuses that count as the same decision when locating the decision commit:
# a PEP that went Accepted -> Final was decided when it became Accepted.
_DECISION_GROUP = {s: frozenset({s}) for s in config.CANONICAL_STATUSES} | {
    s: frozenset({"Accepted", "Provisional", "Final"}) for s in ("Accepted", "Provisional", "Final")
}


@dataclass
class Version:
    """The PEP file as of one commit that touched it."""

    sha: str
    ts: int  # committer timestamp (ordering)
    date: str  # committer date (committer's time zone), when the change reached the repository
    author_date: str  # author date (author's time zone)
    change: str  # A/M/R/D/T
    path: str
    status: str | None
    status_raw: str | None
    status_rule: str


@dataclass
class PepRecord:
    """Everything extracted for one PEP."""

    number: int
    path: str
    title: str | None = None
    author_raw: str | None = None
    sponsor_raw: str | None = None
    bdfl_delegate_raw: str | None = None
    pep_delegate_raw: str | None = None
    status_raw: str | None = None
    type_raw: str | None = None
    topic: str | None = None
    created_raw: str | None = None
    python_version: str | None = None
    post_history_raw: str | None = None
    resolution_raw: str | None = None
    discussions_to: str | None = None
    superseded_by: str | None = None
    replaces: str | None = None
    # normalised values
    status: str | None = None
    type: str | None = None
    created: str | None = None
    created_format: str | None = None
    resolution_date: str | None = None
    post_history_count: int = 0
    # history
    n_commits: int = 0
    paths: list[str] = field(default_factory=list)
    first_commit: str | None = None
    first_commit_date: str | None = None
    first_commit_bulk: bool = False
    renamed_txt_to_rst: bool = False
    moved_into_peps_dir: bool = False
    decision_commit: str | None = None
    decision_subject: str | None = None
    decision_date: str | None = None
    decision_author_date: str | None = None
    decision_at_first_commit: bool = False
    relabelled_from_active: bool = False  # final yes-run entered from Active (see D1 rule)
    final_date: str | None = None  # start of the final run of status Final (Final PEPs only)
    status_path: list[tuple[str, str]] = field(default_factory=list)  # (date, status) changes


def _assign_lineages(
    commits: list[gitio.Commit], numbers: set[int]
) -> dict[int, list[tuple[gitio.Commit, gitio.FileChange]]]:
    """Attribute every file change in the history to the PEP whose file it is.

    Walks commits newest -> oldest (topological order). A path belongs to PEP N if its name
    is pep-N.txt/.rst (with or without peps/), or if it was later renamed into PEP N's file
    (tracked in `alias`, like `git log --follow` but for all files in one pass).
    """
    alias: dict[str, int] = {}
    events: dict[int, list[tuple[gitio.Commit, gitio.FileChange]]] = defaultdict(list)
    for commit in commits:
        swaps: tuple[tuple[str, int], ...] = config.FILE_SWAPS.get(commit.sha, ())
        for change in commit.changes:
            number = alias.get(change.new_path)
            if number is None:
                match = PEP_PATH.match(change.new_path)
                number = int(match.group(1)) if match else None
            if number is None or number not in numbers:
                continue
            events[number].append((commit, change))
            if change.status == "R" and change.old_path != change.new_path:
                old_match = PEP_PATH.match(change.old_path)
                if old_match is None or int(old_match.group(1)) != number:
                    alias[change.old_path] = number
            if change.status == "A":
                alias.pop(change.new_path, None)
        # Files that exchanged content in this commit: older versions of each path belong
        # to the other PEP (applied after the commit itself, which already has new content).
        alias.update(dict(swaps))
    return events


def _status_of(
    blob_text: str, skipped: list[str] | None = None
) -> tuple[str | None, str | None, str]:
    fields = headers.parse_preamble(blob_text, skipped)
    if not fields:
        return None, None, "no_preamble"
    raw = headers.get_field(fields, "Status")
    result = normalise.normalise_status(raw)
    return result.status, raw, result.rule


def extract(repo: Path, out_dir: Path) -> list[PepRecord]:  # noqa: PLR0912, PLR0915 - linear pipeline
    """Build the PEP records and the extraction part of the cleaning log."""
    gitio.require_commit(repo)
    log = CleaningLog()
    tree = gitio.ls_tree(repo)

    # ---- which files are PEPs -------------------------------------------------------
    r_non_pep = log.rule(
        "files_non_pep",
        "files",
        "excluded",
        "files",
        "Files in the tree that are not PEP documents peps/pep-NNNN.rst (images, scripts, "
        "Sphinx infrastructure, the PEP template, test fixtures)",
    )
    r_test_peps = log.rule(
        "files_test_fixture_peps",
        "files",
        "excluded",
        "files",
        "Files named like PEPs outside peps/ (rendering-system test fixtures)",
    )
    r_pep0 = log.rule(
        "files_pep0_index",
        "files",
        "excluded",
        "files",
        "PEP 0 (the index) at the pinned commit; it is generated at build time, so 0 is expected",
    )
    pep_files: dict[int, tuple[str, str]] = {}
    for path, sha in tree:
        match = re.fullmatch(r"peps/pep-(\d{4})\.rst", path)
        if match is None:
            if re.search(r"pep-\d{4}\.(rst|txt)$", path):
                r_test_peps.add(path, "not under peps/")
            else:
                r_non_pep.add(path)
            continue
        number = int(match.group(1))
        if number == 0:
            r_pep0.add(path)
            continue
        pep_files[number] = (path, sha)

    records: dict[int, PepRecord] = {}
    r_latin1 = log.rule(
        "headers_latin1_fallback",
        "headers",
        "normalised",
        "file versions",
        "File versions that are not valid UTF-8 and were decoded as Latin-1",
    )
    log.rule(
        "headers_non_header_lines_skipped",
        "headers",
        "normalised",
        "lines",
        "Lines inside a preamble that are not 'Name: value' headers (e.g. 'Version "
        "$Revision$' without a colon in old revisions); skipped instead of ending the "
        "preamble",
    )
    r_no_preamble = log.rule(
        "headers_missing_preamble",
        "headers",
        "excluded",
        "PEPs",
        "PEP files at the pinned commit without a parseable header block",
    )
    r_missing = log.rule(
        "headers_missing_required",
        "headers",
        "flagged",
        "PEPs",
        "PEPs missing a header PEP 1 requires (PEP, Title, Author, Status, Type, Created)",
    )
    r_num_mismatch = log.rule(
        "headers_number_mismatch",
        "headers",
        "flagged",
        "PEPs",
        "PEP header number differs from the number in the file name",
    )
    r_padding = log.rule(
        "headers_alignment_whitespace",
        "headers",
        "normalised",
        "PEPs",
        "Header values padded with extra spaces for column alignment (e.g. 'Status:      "
        "Final'); whitespace stripped",
    )

    with gitio.BlobReader(repo) as reader:
        for number in sorted(pep_files):
            path, sha = pep_files[number]
            raw = reader.read(sha)
            text, fell_back = headers.decode(raw)
            if fell_back:
                r_latin1.add(f"PEP {number:04d}", "pinned version")
            skipped_lines: list[str] = []
            fields = headers.parse_preamble(text, skipped_lines)
            for line in skipped_lines:
                log.rules["headers_non_header_lines_skipped"].add(
                    f"PEP {number:04d} (pinned)", repr(line)
                )
            if not fields:
                r_no_preamble.add(f"PEP {number:04d}", path)
                continue
            rec = PepRecord(number=number, path=path)
            for name, attr in KEPT_FIELDS.items():
                setattr(rec, attr, headers.get_field(fields, name))
            missing = [
                h
                for h in ("PEP", "Title", "Author", "Status", "Type", "Created")
                if headers.get_field(fields, h) is None
            ]
            if missing:
                r_missing.add(f"PEP {number:04d}", "missing " + ", ".join(missing))
            header_no = (headers.get_field(fields, "PEP") or "").strip()
            if header_no != str(number):
                r_num_mismatch.add(f"PEP {number:04d}", f"header says {header_no!r}")
            for line in text.split("\n"):
                if not line.strip():
                    break
                if re.match(r"^[A-Za-z-]+:\s{2,}\S", line):
                    r_padding.add(f"PEP {number:04d}", line.split(":", 1)[0])
                    break
            records[number] = rec

        _normalise_current(records, log)
        _add_history(repo, records, reader, log)

    out_dir.mkdir(parents=True, exist_ok=True)
    data = [asdict(records[n]) for n in sorted(records)]
    (out_dir / "peps.json").write_text(
        json.dumps(data, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8"
    )
    log.to_json(out_dir / "cleaning_extract.json")
    # Snapshot metadata: the pinned commit's own date (committer's time zone) is the
    # reference "now" for ages, so no result depends on the day the code runs.
    pinned_date = gitio.run_git(["show", "-s", "--format=%cI", config.PEPS_COMMIT], repo).decode()[
        :10
    ]
    (out_dir / "meta.json").write_text(
        json.dumps({"pinned_commit": config.PEPS_COMMIT, "pinned_commit_date": pinned_date}) + "\n",
        encoding="utf-8",
    )
    return [records[n] for n in sorted(records)]


def _normalise_current(records: dict[int, PepRecord], log: CleaningLog) -> None:
    """Normalise status, type, dates of the pinned headers."""
    r_status = log.rule(
        "status_current_normalised",
        "statuses",
        "normalised",
        "PEPs",
        "Current Status value that needed case/space/synonym/typo normalisation",
    )
    r_status_bad = log.rule(
        "status_current_unknown",
        "statuses",
        "excluded",
        "PEPs",
        "Current Status missing or not a PEP 1 status (cannot be classified)",
    )
    r_type = log.rule(
        "type_normalised",
        "headers",
        "normalised",
        "PEPs",
        "Type value not exactly one of Standards Track/Informational/Process",
    )
    r_created_fmt = log.rule(
        "created_format",
        "dates",
        "info",
        "PEPs",
        "Created header date formats seen (all parsed without locale)",
    )
    r_created_bad = log.rule(
        "created_unparseable",
        "dates",
        "excluded",
        "PEPs",
        "Created header missing or unparseable; excluded from time analysis",
    )
    r_res_date = log.rule(
        "resolution_has_date",
        "dates",
        "info",
        "PEPs",
        "Resolution header carrying an explicit DD-Mon-YYYY date (used as a second "
        "decision-date source)",
    )
    types = {"standards track": "Standards Track", "informational": "Informational"}
    types["process"] = "Process"
    formats: Counter[str] = Counter()
    for number, rec in sorted(records.items()):
        label = f"PEP {number:04d}"
        res = normalise.normalise_status(rec.status_raw)
        rec.status = res.status
        if res.rule != "exact" and res.status is not None:
            r_status.add(label, f"{rec.status_raw!r} -> {res.status} ({res.rule})")
        if res.status is None:
            r_status_bad.add(label, f"Status {rec.status_raw!r}")
        tkey = " ".join((rec.type_raw or "").split()).casefold()
        rec.type = types.get(tkey)
        if rec.type != rec.type_raw:
            r_type.add(label, f"{rec.type_raw!r} -> {rec.type}")
        created, fmt = normalise.parse_date(rec.created_raw)
        rec.created = created.isoformat() if created else None
        rec.created_format = fmt
        if created is None:
            r_created_bad.add(label, f"Created {rec.created_raw!r}")
        else:
            formats[fmt] += 1
        res_date, _ = normalise.parse_date(rec.resolution_raw)
        if res_date is not None and rec.resolution_raw and "://" in rec.resolution_raw:
            # Only explicit dates in the link text count; URLs such as
            # .../2012-June/... carry only a month.
            text_part = rec.resolution_raw.split("<", 1)[0]
            res_date, _ = normalise.parse_date(text_part)
        if res_date is not None:
            rec.resolution_date = res_date.isoformat()
            r_res_date.add(label)
        rec.post_history_count = len(normalise.parse_all_dates(rec.post_history_raw))
    for fmt, count in sorted(formats.items()):
        r_created_fmt.add(fmt, f"{count} PEPs", count=count)


def _add_history(  # noqa: PLR0912, PLR0915 - one pass over the history, kept together
    repo: Path, records: dict[int, PepRecord], reader: gitio.BlobReader, log: CleaningLog
) -> None:
    """Rebuild each PEP file's history and locate first and decision commits."""
    commits = gitio.log_with_changes(repo)
    pinned_ts = gitio.commit_timestamp(repo)
    events = _assign_lineages(commits, set(records))

    r_follow = log.rule(
        "history_renames_followed",
        "history",
        "info",
        "PEPs",
        "PEPs whose file was renamed at least once; history followed across renames",
    )
    r_txt = log.rule(
        "history_txt_to_rst",
        "history",
        "info",
        "PEPs",
        "PEPs whose history includes a pep-NNNN.txt file later renamed to .rst",
    )
    r_move = log.rule(
        "history_moved_into_peps_dir",
        "history",
        "info",
        "PEPs",
        "PEPs whose file was moved from the repository root into peps/ (2023)",
    )
    r_readd = log.rule(
        "history_readded",
        "history",
        "flagged",
        "PEPs",
        "PEPs whose file was deleted and added again (lineage joined by PEP number)",
    )
    r_hist_status = log.rule(
        "status_history_normalised",
        "statuses",
        "normalised",
        "file versions",
        "Historic file versions whose Status needed normalisation (value -> canonical)",
    )
    r_hist_unknown = log.rule(
        "status_history_unusable",
        "statuses",
        "fallback",
        "file versions",
        "Historic file versions with no preamble or no/unknown Status; the previous "
        "version's status is carried forward",
    )
    r_bulk = log.rule(
        "history_bulk_add_commits",
        "history",
        "flagged",
        "commits",
        f"Commits adding >= {config.BULK_ADD_THRESHOLD} PEP files at once (bulk "
        "import/placeholder batches); their date is not the PEPs' creation date",
    )
    r_bulk_peps = log.rule(
        "history_first_commit_bulk",
        "history",
        "fallback",
        "PEPs",
        "PEPs first added in a bulk commit; 'first commit' measures fall back to the "
        "Created header",
    )
    r_tool_commits = log.rule(
        "history_conversion_tool_commits",
        "history",
        "info",
        "commits",
        "Commits touching PEP files made by repository-conversion tooling or with an "
        "unknown author (CVS -> SVN -> Mercurial -> git conversions)",
    )
    r_decided_at_add = log.rule(
        "history_status_at_first_commit",
        "history",
        "flagged",
        "PEPs",
        "Non-draft PEPs whose current status was already set in the first committed version, "
        "so "
        "the decision commit equals the file's first commit",
    )
    r_draft_unchanged = log.rule(
        "history_draft_never_changed",
        "history",
        "info",
        "PEPs",
        "Draft PEPs whose status never changed since the first commit (no decision yet)",
    )
    r_relabel = log.rule(
        "history_active_to_final_relabel",
        "history",
        "flagged",
        "PEPs",
        "PEPs whose final Accepted/Final run was entered from Active: housekeeping relabels "
        "of living documents (release schedules, elections, plans). Counted as Final in "
        "outcomes, excluded from time-to-decision because the relabel date is not a decision",
    )
    r_reordered = log.rule(
        "history_topo_order_differs_from_dates",
        "history",
        "normalised",
        "PEPs",
        "PEPs whose commits come out of `git log --topo-order` in a different order than "
        "their committer dates (parallel Mercurial-era branches); versions re-sorted by date",
    )
    r_non_chrono = log.rule(
        "history_non_chronological_status_path",
        "history",
        "flagged",
        "PEPs",
        "Versions not in committer-timestamp order after sorting (check, expected 0)",
    )
    r_local_dates = log.rule(
        "history_local_dates_out_of_order",
        "history",
        "info",
        "PEPs",
        "Status paths whose local commit dates go backwards although the timestamps go "
        "forwards (consecutive commits made in different time zones; at most one day)",
    )
    r_swap = log.rule(
        "history_file_swaps",
        "history",
        "normalised",
        "PEPs",
        "PEPs whose files exchanged content in one commit (an edit, not a rename); older "
        "history of each file is attributed to the other PEP",
    )
    for sha, pairs in sorted(config.FILE_SWAPS.items()):
        for path, number in pairs:
            if number in records:
                r_swap.add(f"PEP {number:04d}", f"history of {path} before {sha[:12]}")
    r_no_history = log.rule(
        "history_missing",
        "history",
        "excluded",
        "PEPs",
        "PEPs without any commit in the history (should not happen)",
    )

    # Bulk adds: commits whose 'A' events start the lineage of many PEPs.
    adds_per_commit: Counter[str] = Counter()
    for number in records:
        evs = events.get(number, [])
        if evs:
            adds_per_commit[evs[-1][0].sha] += 1
    bulk = {sha for sha, k in adds_per_commit.items() if k >= config.BULK_ADD_THRESHOLD}
    by_sha = {c.sha: c for c in commits}
    for sha in sorted(bulk, key=lambda s: by_sha[s].committer_ts):
        r_bulk.add(
            sha,
            f"{by_sha[sha].committer_date}, adds {adds_per_commit[sha]} PEP files",
        )

    tool_shas, subjects = _commit_metadata(repo)

    r_bulk_rename = log.rule(
        "history_bulk_rename_commits",
        "history",
        "info",
        "commits",
        f"Commits renaming >= {config.BULK_RENAME_THRESHOLD} PEP files (bulk .txt->.rst "
        "rename and its revert in 2017, move into peps/ in 2023); followed as renames, "
        "never a first commit",
    )
    r_bulk_rename_status = log.rule(
        "history_bulk_rename_status_change",
        "history",
        "flagged",
        "file versions",
        "Status changes that happen inside a bulk-rename commit (expected 0; such a "
        "change would be ignored as a decision)",
    )
    renames_per_commit = Counter(
        c.sha
        for c in commits
        for ch in c.changes
        if ch.status == "R" and PEP_PATH.match(ch.new_path)
    )
    bulk_rename = {
        sha for sha, k in renames_per_commit.items() if k >= config.BULK_RENAME_THRESHOLD
    }
    for sha in sorted(bulk_rename, key=lambda x: by_sha[x].committer_ts):
        r_bulk_rename.add(
            sha,
            f"committer date {by_sha[sha].committer_date}, author date "
            f"{by_sha[sha].author_date}, {renames_per_commit[sha]} PEP files: "
            f"{subjects.get(sha, '')}",
        )
    touched_tool: set[str] = set()

    for number, rec in sorted(records.items()):
        label = f"PEP {number:04d}"
        evs = events.get(number)
        if not evs:
            r_no_history.add(label)
            continue
        # `evs` is newest-first in topological order. Old Mercurial-era branches make that
        # order differ from the date order, so sort by committer timestamp (ties keep the
        # topological order) before reading the status sequence.
        topo_oldest_first = list(reversed(evs))
        chronological = sorted(
            topo_oldest_first, key=lambda ev: ev[0].committer_ts
        )  # sorted() is stable
        if [c.sha for c, _ in chronological] != [c.sha for c, _ in topo_oldest_first]:
            r_reordered.add(label)
        rec.n_commits = len({c.sha for c, _ in chronological})
        paths = []
        for _, ch in chronological:
            for p in (ch.old_path, ch.new_path):
                if p not in paths:
                    paths.append(p)
        rec.paths = paths
        if any(ch.status == "R" for _, ch in chronological):
            r_follow.add(label)
        if any(
            ch.status == "R" and ch.old_path.endswith(".txt") and ch.new_path.endswith(".rst")
            for _, ch in chronological
        ):
            r_txt.add(label)
            rec.renamed_txt_to_rst = True
        if any(
            ch.status == "R" and "/" not in ch.old_path and ch.new_path.startswith("peps/")
            for _, ch in chronological
        ):
            r_move.add(label)
            rec.moved_into_peps_dir = True
        n_adds = sum(1 for _, ch in chronological if ch.status == "A")
        if n_adds > 1:
            r_readd.add(label, f"{n_adds} add events")
        first_commit = chronological[0][0]
        rec.first_commit = first_commit.sha
        rec.first_commit_date = first_commit.committer_date
        if first_commit.sha in bulk:
            rec.first_commit_bulk = True
            r_bulk_peps.add(label, f"first commit {first_commit.sha[:12]}")
        for c, _ in chronological:
            if c.sha in tool_shas:
                touched_tool.add(c.sha)

        versions: list[Version] = []
        previous: str | None = None
        for commit, change in chronological:
            if commit.committer_ts > pinned_ts:  # defensive: cannot happen for log <pinned>
                continue
            if change.status == "D":
                continue
            text, fell_back = headers.decode(reader.read(change.new_blob))
            if fell_back:
                log.rules["headers_latin1_fallback"].add(label, f"version {commit.sha[:12]}")
            skipped_lines = []
            status, raw, rule = _status_of(text, skipped_lines)
            for line in skipped_lines:
                log.rules["headers_non_header_lines_skipped"].add(
                    f"{label} @ {commit.sha[:12]}", repr(line)
                )
            if status is None:
                r_hist_unknown.add(f"{label} @ {commit.sha[:12]}", f"{rule}: {raw!r}")
                status = previous
            elif rule != "exact":
                r_hist_status.add(f"{label} @ {commit.sha[:12]}", f"{raw!r} -> {status}")
            if status is None:
                continue
            if commit.sha in bulk_rename:
                if previous is not None and status != previous:
                    r_bulk_rename_status.add(
                        f"{label} @ {commit.sha[:12]}", f"{previous} -> {status}"
                    )
                # A bulk rename never changes or sets a status: keep the previous one.
                status = previous or status
            versions.append(
                Version(
                    commit.sha,
                    commit.committer_ts,
                    commit.committer_date,
                    commit.author_date,
                    change.status,
                    change.new_path,
                    status,
                    raw,
                    rule,
                )
            )
            previous = status

        # Collapse to the sequence of status changes.
        for v in versions:
            if not rec.status_path or rec.status_path[-1][1] != v.status:
                rec.status_path.append((v.date, v.status))  # type: ignore[arg-type]
        stamps = [v.ts for v in versions]
        if stamps != sorted(stamps):
            r_non_chrono.add(label)
        path_dates = [d for d, _ in rec.status_path]
        if path_dates != sorted(path_dates):
            r_local_dates.add(label, " -> ".join(f"{d} {st}" for d, st in rec.status_path))

        if rec.status is None or not versions:
            continue
        group = _DECISION_GROUP[rec.status]
        start = len(versions)
        while start > 0 and versions[start - 1].status in group:
            start -= 1
        if start == len(versions):
            # Last historic version disagrees with the pinned header: cannot happen because
            # the pinned version is the last version; kept as a guard.
            continue
        decision = versions[start]
        rec.decision_commit = decision.sha
        rec.decision_subject = subjects.get(decision.sha)
        rec.decision_date = decision.date
        rec.decision_author_date = decision.author_date
        rec.decision_at_first_commit = start == 0
        if start == 0:
            if rec.status == "Draft":
                r_draft_unchanged.add(label)
            else:
                r_decided_at_add.add(label, rec.status)
        elif group == _DECISION_GROUP["Final"] and versions[start - 1].status == "Active":
            # Active -> Final: a living Informational/Process document relabelled when it
            # was closed (release schedules, elections, plans), not an acceptance decision.
            rec.relabelled_from_active = True
            r_relabel.add(label, f"Active -> {decision.status} on {decision.date}")
        if rec.status == "Final":
            fstart = len(versions)
            while fstart > 0 and versions[fstart - 1].status == "Final":
                fstart -= 1
            rec.final_date = versions[fstart].date

    for sha in sorted(touched_tool):
        r_tool_commits.add(sha, tool_shas[sha])


def _commit_metadata(repo: Path) -> tuple[dict[str, str], dict[str, str]]:
    """Return (conversion-tool commits, subject of every commit) reachable from the pin.

    Conversion-tool commits are those authored by 'cvs2svn' or 'unknown' (artefacts of the
    CVS -> SVN -> Mercurial -> git history conversions). Author names of people are not kept.
    """
    out = gitio.run_git(
        ["log", config.PEPS_COMMIT, "--format=%H%x09%an%x09%ad%x09%s", "--date=short"], repo
    )
    tools: dict[str, str] = {}
    subjects: dict[str, str] = {}
    for line in out.decode("utf-8", "replace").splitlines():
        sha, author, date, subject = line.split("\t", 3)
        subjects[sha] = subject
        if re.fullmatch(r"cvs2svn|unknown", author.strip(), re.IGNORECASE):
            tools[sha] = f"author '{author}', {date}"
    return tools, subjects
