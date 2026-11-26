"""Single source of truth for paths, the pinned commit and analysis parameters."""

from __future__ import annotations

import datetime as dt
from pathlib import Path

# Repository root, resolved from this file: src/pep_analysis/config.py -> repo root.
REPO_ROOT: Path = Path(__file__).resolve().parents[2]

# Where the studied repository is cloned and where every generated file goes.
# Both directories are listed in .gitignore.
DATA_DIR: Path = REPO_ROOT / "data"
PEPS_CLONE_DIR: Path = DATA_DIR / "peps"
OUTPUT_DIR: Path = REPO_ROOT / "output"
REPORT_PATH: Path = REPO_ROOT / "docs" / "report.md"
# Documents whose numbers `verify-report` checks against output/ (same convention in both).
CHECKED_DOCUMENTS: tuple[Path, ...] = (REPORT_PATH, REPO_ROOT / "README.md")

PEPS_REMOTE_URL = "https://github.com/python/peps"

# The pinned snapshot of python/peps. Every file is read with `git show <PEPS_COMMIT>:<path>`
# and every history command is `git log <PEPS_COMMIT> ...`, so nothing newer is ever used.
# This was the head of `main` when the work started. Committer date as recorded by git:
# 2026-11-23 23:38:01 +0200 (= 2026-11-23 21:38:01 UTC).
PEPS_COMMIT = "af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58"

# Permalink prefix for files of the studied repository at the pinned commit.
PEPS_PERMALINK_PREFIX = f"{PEPS_REMOTE_URL}/blob/{PEPS_COMMIT}/"

# Process-change dates, all checked against primary sources in the studied repository at the
# pinned commit (commit hashes below are ancestors of PEPS_COMMIT) or in the mail archives
# listed in docs/links.md. Each era starts on its date (inclusive) and ends the day before
# the next one.
#
# All commit dates are calendar dates in the time zone recorded with the commit (what
# `git log --date=short` shows), not UTC: the BDFL's acceptance of PEP 572 was committed on
# 2018-07-11 17:54 -0700 (commit 8846efd6), before the resignation message of 2018-07-12,
# but falls on 2018-07-12 in UTC.
#
# 1) Decision-authority eras, applied to the date of the decision commit.
PROCESS_CHANGES: tuple[tuple[str, dt.date, str], ...] = (
    # End of the BDFL role: "Transfer of power" message to python-committers, 2018-07-12;
    # PEP 13 records BDFL governance "from inception until July 2018".
    ("interregnum", dt.date(2018, 7, 12), "BDFL steps down"),
    # First Steering Council elected (vote closed 2019-02-04 12:00 UTC, PEP 8100); PEP 1
    # rewritten for the council on 2019-02-21 (commit 83687f6e).
    ("steering_council", dt.date(2019, 2, 4), "First Steering Council"),
)
# Label of the era before the first process change.
FIRST_ERA = ("bdfl", "BDFL era")

# 2) Participation split, applied to the Created date: PEP 1 introduces the core-developer
#    sponsor requirement and the Sponsor header on 2019-03-04 (commit c58d32c3).
SPONSOR_RULE_DATE = dt.date(2019, 3, 4)

# 3) Discussion-venue changes, applied to the Created date:
#    Discussions-To becomes required in PEP 1 on 2022-02-22 (commit b1e81ac1);
#    python-dev -> Discourse as the official venue on 2022-09-20 (commit b18ca66c).
DISCUSSIONS_TO_REQUIRED_DATE = dt.date(2022, 2, 22)
DISCOURSE_DATE = dt.date(2022, 9, 20)

# Data-quality boundaries (not process splits), used for flags in the cleaning log:
# "Withdrawn" was added to PEP 1's status list on 2007-06-19 (commit 7eb1a2d8, "Add the
# missing 'Withdrawn' status as acceptable"); the status was already used before that, so
# the analysis flags rejections dated before the first use of Withdrawn found in the status
# histories and keeps this date as context. The Resolution header exists since
# 2010-04-30 (commit 5d9da43a); the decision date as Resolution link text since 2024-10-16
# (commit c56c5c52).
WITHDRAWN_STATUS_DATE = dt.date(2007, 6, 19)

# The BDFL-Delegate header was added to PEP 1 on 2012-05-05 (commit fcbc01ee, committed
# 2012-05-05 22:56 +10:00) and first used on 2012-05-06 for PEP 3151 (commit ddc930b4).
# Before this date no PEP could name a delegate in its header, so delegate shares are also
# reported with the BDFL era split at this date.
DELEGATE_HEADER_DATE = dt.date(2012, 5, 6)
RESOLUTION_HEADER_DATE = dt.date(2010, 4, 30)

# Governance-model PEPs 8010-8016 were decided together by the core-developer vote of
# December 2018 (PEP 8001; PEP 8016 accepted, the others rejected on 2018-12-17). They are
# flagged and also reported separately from ordinary rejections.
GOVERNANCE_VOTE_PEPS: frozenset[int] = frozenset(range(8010, 8017))

# Eras with fewer decisions than this are reported as counts only (rates and medians left
# blank): the 2018-07-12 -> 2019-02-03 interregnum holds a handful of decisions, mostly the
# governance vote, and is anecdotal.
MIN_DECISIONS_FOR_RATES = 20

# Two PEP files that exchanged content in one commit (an edit, not a rename): "With Carl's
# permission, swap PEPs 404 and 405" (commit f15f4394, 2011-11-13). Before that commit,
# pep-0404.txt held today's PEP 405 and pep-0405.txt today's PEP 404.
FILE_SWAPS: dict[str, tuple[tuple[str, int], ...]] = {
    "f15f43943fa8318e95cece58005d3fd032855323": (("pep-0404.txt", 405), ("pep-0405.txt", 404)),
}

# PEPs with an official status that are April Fools' jokes by their own text at the pinned
# commit. They stay in the main counts (their status is real) and a sensitivity variant
# of the "no" rate leaves them out.
LIKELY_JOKE_PEPS: dict[int, str] = {
    # Created 01-Apr-2003; rejected because the community could not agree "whether nine
    # should be represented as IX ... or VIIII"; "the author thinks this is the easiest
    # way to get his name on a PEP".
    313: "Roman numeral literals",
    # Created 01-Apr-2007; Unicode-symbol type declarators justified by the "PSU" and
    # "measure up to Perl 6".
    3117: "Postfix type declarations",
}

# PEPs listed in output/tables/spot_checks.md (pipeline-side values for the hand checks in
# the report): typical and awkward cases (renamed, swapped, old headers, era boundary,
# governance vote, relabels, delegates, recent drafts).
SPOT_CHECK_PEPS: tuple[int, ...] = (
    1, 8, 13, 201, 204, 245, 250, 357, 404, 418, 458, 484, 501, 572, 618, 622, 734, 820,
    838, 3120, 3136, 3150, 8016, 8100,
)  # fmt: skip

# Commits renaming at least this many PEP files (bulk renames/moves such as bb0e518e and its
# revert cf3bad5a in 2017, and the move into peps/ 08d688fd in 2023) are checked to make
# sure they change no status; they never count as a status change or a first commit.
BULK_RENAME_THRESHOLD = 50

# A commit that *adds* at least this many PEP files at once is treated as a bulk import:
# its date says when the file entered the repository, not when the PEP was written.
# The history has no large import (the CVS/SVN/Mercurial history was converted with it);
# the largest batches are the initial 2000 commit (6 files, of which 5 are PEPs besides the
# PEP 0 index) and the 2018 governance placeholder PEPs (7 files), so a low threshold is
# used to catch exactly these.
BULK_ADD_THRESHOLD = 5

# A commit that sets the final status of at least this many PEPs at once is a batch
# status update (housekeeping sweeps, or a vote deciding several PEPs together). Its date is
# a real repository event, but for housekeeping it can lag the real decision by years, so
# time-to-decision is also reported without these PEPs.
BATCH_DECISION_THRESHOLD = 5

# The nine statuses PEP 1 defines, plus "April Fool!" which is not a PEP 1 status (used only
# by PEP 401; recognised here so that it can be excluded by a logged rule). Normalisation
# maps case/spacing variants and known historic synonyms to these spellings.
CANONICAL_STATUSES: tuple[str, ...] = (
    "Draft",
    "Active",
    "Accepted",
    "Provisional",
    "Deferred",
    "Rejected",
    "Withdrawn",
    "Final",
    "Superseded",
    "April Fool!",
)

# Historic status spellings that are not just case/whitespace variants of a canonical status.
# Filled from what the history actually contains; every use is counted in the cleaning log.
STATUS_SYNONYMS: dict[str, str] = {
    "approved": "Accepted",
    "complete": "Final",
    "completed": "Final",
    "implemented": "Final",
    # "Replaced" was renamed "Superseded" in PEP 1 on 2011-03-04 (commit 8740ed37).
    "replaced": "Superseded",
    "postponed": "Deferred",
    # PEP 0 in 2000 lists "Incomplete PEPs (only an abstract)" with status code D (Draft),
    # commit 0e1ff617.
    "incomplete": "Draft",
}

# Author strings that name a group rather than a person; excluded from person counts.
GROUP_AUTHOR_PATTERNS: tuple[str, ...] = (
    r"^the python core team",
    r"\bcommunity$",
    r"\bteam$",
)

# Top-N cut-offs for authorship concentration.
TOP_N: tuple[int, ...] = (1, 5, 10, 20)
