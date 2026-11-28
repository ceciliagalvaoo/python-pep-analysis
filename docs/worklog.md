# Worklog

Step-by-step log of the work, in the order it happened. Commands are run from the repository
root in WSL (Ubuntu 24.04.3 LTS) unless noted.

## 2026-11-25

### Choosing the snapshot

- The clone of python/peps was already in `data/peps` (full clone, `git clone
  https://github.com/python/peps data/peps`).
- Pinned commit: `af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58`, the head of `main` when I started
  the work (committer date 2026-11-23 23:38:01 +0200 as recorded by git, i.e. 21:38:01 UTC). I picked the latest commit rather than an
  older "round" one so the analysis covers everything that existed when I started, and fixed it
  immediately so nothing newer can leak in.

  ```sh
  git -C data/peps log -1 --format='%H %ci' af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58
  ```

- The hash lives in one place: `src/pep_analysis/config.py` (`PEPS_COMMIT`).

### Toolchain and project skeleton

- `uv --version` -> 0.13.10; `git --version` -> 2.43.0.
- `uv python list` offered 3.14.10 as the newest stable 3.14 patch; I pinned it exactly
  (`.python-version` and `requires-python = "==3.14.10"`, `python-preference = "only-managed"`),
  so uv downloads that interpreter instead of using whatever is on the machine.

  ```sh
  uv init --package --name pep-analysis --python 3.14.10 --vcs none --no-readme .
  uv add matplotlib          # only runtime dependency (charts); pinned to 3.11.2
  uv add --dev ruff pytest   # pinned to ruff 0.17.6, pytest 9.2.0
  ```

- No pandas: the data is ~750 records, so the standard library (`csv`, `json`, `statistics`)
  is enough and keeps the lockfile small.
- No Makefile: `make` would be one more program in the toolchain. Everything runs through
  `uv run pep-analysis <command>`.
- Added LICENSE (MIT), `.gitignore` (`data/`, `output/`, venv, caches), `.gitattributes`
  (`* text=auto eol=lf`, PNG etc. binary), `.editorconfig`.
- Ruff: formatter plus E, W, F, I, N, D, UP, B, S, A, C4, DTZ, T20, PT, RET, SIM, PTH, ERA, PL,
  RUF, PERF, FURB. Ignored rules each have a comment in `pyproject.toml` (S603/S607 because
  calling `git` is the point; PLR2004/PLR0913 for readability).

### Exploring the repository at the pinned commit

```sh
P=af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58
git -C data/peps ls-tree -r --name-only $P | grep -cE '^peps/pep-[0-9]{4}\.(rst|txt)$'   # 748
git -C data/peps rev-list --count $P                                                    # 11721
git -C data/peps log $P --reverse --format='%H %ad %an %s' --date=iso | head -5
```

Findings that shaped the code:

- All 748 PEP files are `peps/pep-NNNN.rst`; there is no PEP 0 file (the index is generated).
  Four more `pep-9000..9003.rst` files are test fixtures of the rendering system.
- Every current header is parseable; the only oddity at the pinned commit is column-aligned
  padding (`Status:            Deferred`) in 6 PEPs. All `Created` dates use `DD-Mon-YYYY`.
- Historic file versions are messier: statuses `Incomplete`, `Replaced`, `Approved`,
  `Complete`, `Finished`, `Postponed`, `Acepted`, `Withdrawal`, empty/missing statuses, and
  versions that are not UTF-8. I map them with explicit tables (no fuzzy matching) and count
  every use in the cleaning log. "Incomplete" -> Draft is justified by the 2000 PEP 0, which
  lists "Incomplete PEPs (only an abstract)" with status code D (`git show 0e1ff617:pep-0000.txt`).
- Renames: the file of an old PEP moved `pep-NNNN.txt` -> `pep-NNNN.rst` -> `peps/pep-NNNN.rst`.
  A bulk `.txt`->`.rst` rename (bb0e518e) was reverted (cf3bad5a) in 2017, and all files moved
  into `peps/` in 08d688fd (2023-09-09). A naive `git log -- peps/pep-NNNN.rst` would date
  every old PEP to 2023.
- I expected a bulk import (the Mercurial -> git migration) to have created all files at
  once, but there is none: the CVS/SVN/Mercurial history was converted with the files. The
  biggest "add" commits are the initial 2000 commit (5 PEPs plus PEP 0) and the 2018
  governance placeholders (7 PEPs). I kept a detection rule (threshold 5 files) so this is
  measured, not assumed.

### History extraction design

- Instead of one `git log --follow` per PEP (~750 git processes, and `--follow` tracks a
  single path with its own heuristics), I run a single
  `git log <PINNED> --topo-order --raw -z -M --no-abbrev` (about 1.5 s) and rebuild each PEP's
  lineage in Python, walking newest to oldest and following renames, like `--follow` for all
  files at once. Historic headers are read through one `git cat-file --batch` process
  (16k blobs in ~7 s).
- The rename limit must be lifted (`-c diff.renameLimit=0`) or git may give up on the 2023
  move of 600+ files. The option is passed per call; no git config file is changed. Each git
  call also ignores user/system git config (`GIT_CONFIG_GLOBAL=/dev/null`,
  `GIT_CONFIG_NOSYSTEM=1`) so results do not depend on the machine.
- Safety net: `run_git` refuses `log`, `show`, `ls-tree`, `rev-list`, `diff`, `blame` unless an
  argument is a full 40-character hash, so nothing can silently read `HEAD` or the working tree.
  `fetch` clones with `--no-checkout` (no working tree at all), fetches if the commit is
  missing and fails loudly if it is still missing, or if the clone is shallow.
- Decision date = committer date of the first commit of the final run of the current status
  (Accepted/Provisional/Final count as one group, so a PEP that went Accepted -> Final was
  decided when it became Accepted). Committer date = when the change reached the repository.
  Author and committer dates differ by more than a day for only one decision commit, so the
  choice hardly matters, but it is logged.
- Bulk-rename commits are checked: no status changes inside them (rule
  `history_bulk_rename_status_change` = 0), and they never count as a first commit.

### Cleaning and people

- Bug found while checking alias merges: some PEPs obfuscate addresses
  (`Name <jane at example. com>`); my first regex only accepted `@`, so those entries were not
  recognised as "name + address" and the same person appeared twice under two keys. Fixed by
  accepting anything inside `<...>` and de-obfuscating for matching only; the count of such
  entries is in the cleaning log. After the fix the number of distinct sponsors dropped from
  40 to 36 and delegates from 32 to 31.
- People are merged when they share an accent/case/punctuation-free name or an address
  (union-find). Addresses are never written to any output; outputs contain only counts.
- Name changes without a shared address cannot be detected automatically; the headers at the
  pinned commit already use current names, which limits the problem.

### Process-change dates

- I first used placeholder split dates. They were then replaced by dates checked against
  primary sources (commits of the PEP repository and mailing-list messages): 2018-07-12 (end
  of the BDFL role), 2019-02-04 (first Steering Council elected; PEP 1 rewritten 2019-02-21,
  83687f6e), 2019-03-04 (sponsor requirement, c58d32c3), 2022-02-22 (Discussions-To required,
  b1e81ac1), 2022-09-20 (Discourse becomes the main venue, b18ca66c). Each is in `config.py`
  with its source.
- Outcome and time metrics are split by the date of the decision commit; participation and
  venue metrics by the `Created` date (the rules apply when a PEP is submitted).
- PEPs 8010-8016 (governance models) were all decided in one commit on 2018-12-17 (5bd92c74);
  they are flagged and the "no" rate is also reported without them.

### Report/number consistency check

- Convention: in `docs/report.md` every number taken from the output is followed by an HTML
  comment with its key in `output/numbers.json`, e.g. `131<!-- n:outcomes.count.Rejected -->`.
  Tables are pasted between `<!-- table:NAME -->` and `<!-- /table -->` and must equal
  `output/tables/NAME.md`.
- `uv run pep-analysis verify-report` checks both and exits non-zero on any mismatch;
  `--fix` refreshes the table blocks only.

### Problems on my machine

- `uv run pytest` failed at collection with `ModuleNotFoundError: No module named 'yaml'`
  coming from `/opt/ros/jazzy/...`: my shell exports `PYTHONPATH` for an unrelated ROS
  installation, and pytest auto-loaded its plugin. Not a project problem; I run the checks as
  `env -u PYTHONPATH uv run ...` here. A clean container has no `PYTHONPATH`.
- Drawing the six charts takes about 45 s on `/mnt/c` (font rendering reads from the Windows
  file system). Acceptable; on a native Linux file system it is much faster.
- Matplotlib normally writes a font cache to `~/.cache/matplotlib`; `charts.py` sets
  `MPLCONFIGDIR=output/.cache/matplotlib` so nothing is written outside the repository.
  pytest's temporary directory is `output/pytest-tmp` (`--basetemp` in `pyproject.toml`).

### Verification

```sh
uv run ruff format --check .        # 39 files already formatted
uv run ruff check .                 # All checks passed!
env -u PYTHONPATH uv run pytest -q  # 50 passed
```

- Working-tree independence: `tests/test_pinned_snapshot.py` makes a scratch clone
  (`git clone --shared`), checks out an old 2020 commit, edits `pep-0008.txt` and adds a fake
  PEP, then runs the extraction on both clones; `peps.json` and the cleaning log are
  byte-identical.
- Fresh clone: `gitio.fetch()` into a new directory under `output/` (35 s including the
  download), extraction identical to the one from `data/peps` (`cmp` silent).
- Failure path: `fetch` with a non-existent commit raises
  `pinned commit 000... not found in data/peps after fetching https://github.com/python/peps`;
  an abbreviated hash is rejected before any git call.
- Determinism: two full runs from `rm -rf output`, then hashing every file:

  ```sh
  for i in 1 2; do rm -rf output && uv run pep-analysis all >/dev/null \
    && (cd output && find . -type f -not -path './.cache/*' | sort | xargs sha256sum) > data/run$i.sha; done
  diff data/run1.sha data/run2.sha   # no output: 39 files identical
  ```

- `uv run pep-analysis verify-report` on the report skeleton: OK.

### Part 1 research (stakeholder map) and process-change timeline

Pinned commit: `af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58` (2026-11-23 23:38:01 +0200, "PEP 847: link
to living PyPA spec (#5239)"). The clone is in `data/peps`. I read files only with `git show <P>:<path>`,
and every `git log` ends at `<P>`. Below, `P=af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58`.

#### 1. Confirm the snapshot

```
git -C data/peps log -1 --format='%H %ci %s' $P
git -C data/peps show $P:peps/pep-0001.rst | wc -l        # 909 lines
```

#### 2. Read PEP 1 in full (with line numbers for anchors)

```
git -C data/peps show $P:peps/pep-0001.rst | cat -n
```

I took the status list from *PEP Header Preamble* (L635-L636): nine values. The task list I started
from also included "April Fool!". It is **not** in PEP 1, so I checked the tooling:

```
git -C data/peps grep -n -i "april fool" $P -- pep_sphinx_extensions
git -C data/peps show $P:pep_sphinx_extensions/pep_zero_generator/constants.py
git -C data/peps grep -l "^Status: April Fool" $P -- peps      # only peps/pep-0401.rst
```

Decision: report it as a special status that the renderer maps to Rejected, not as a lifecycle
status. I also took the one-line glosses for each status from `pep_headers.py` (L25-L35).

I found two small inconsistencies inside PEP 1 and noted them in the draft instead of resolving
them: (a) the editor checklist (L788-L790) still names only core developers and SC-approved people
as sponsors, while *Finding a sponsor* (L168-L174) lists more groups; (b) L446-L449 asks for a
Resolution on every Accepted/Rejected/Withdrawn PEP, while L680-L683 says it is required for
Standards Track only.

#### 3. Status transitions from the diagram

PEP 1 shows the allowed paths only as an image (`peps/pep-0001/process_flow.svg`). I could not
render it: no SVG rasteriser is installed, and installing one was not an option. Dead end. Instead
I parsed the SVG. A short script with only the standard library read the group `translate()`
offsets, the box rectangles and labels, and the start and end points of every path with an arrow
marker, then matched each end to the nearest box:

```
git -C data/peps show $P:peps/pep-0001/process_flow.svg > <scratch>/flow.svg
python3 -I <scratch>/parse_svg.py <scratch>/flow.svg
```

Result: 11 arrows (Draft→Accepted, Draft→Provisional, Draft→Rejected, Draft→Withdrawn,
Draft→Deferred, Deferred→Draft, Accepted→Final, Provisional→Final, Provisional→Rejected,
Provisional→Withdrawn, Final→Superseded). Active has no arrows. A first pass that ignored group
transforms lost four labels; adding the `translate()` offsets fixed it. I cross-checked the result
against the diagram's history: `3f952997` (2024-04-03) renamed the box "Replaced" to "Superseded",
and `307dda38` (2018-07-08) added Provisional. I added the three transitions that appear only in the
text (L389-L394, L461-L468, L494-L495) and marked them "text only" in the Mermaid diagram.

#### 4. Governance documents

```
git -C data/peps show $P:peps/pep-0013.rst | cat -n
for n in 8000 8001 8002 8010 8011 8012 8013 8014 8015 8016 8100 8101 729 772 609; do
  git -C data/peps show $P:peps/pep-$(printf %04d $n).rst | sed -n '1,/^$/p'; done
git -C data/peps show $P:peps/pep-0729.rst | cat -n | sed -n '150,260p'
git -C data/peps show $P:peps/pep-0772.rst | cat -n | sed -n '1,240p'
git -C data/peps show $P:peps/pep-8016.rst | sed -n '25,45p'
git -C data/peps show $P:peps/pep-8100.rst | cat -n | sed -n '30,40p;130,136p'
git -C data/peps show $P:peps/pep-0609.rst | cat -n | sed -n '160,182p'
```

Finding: at the pinned commit PEP 772 (Packaging Council) is already `Accepted` (Resolution
16-Apr-2026), and PEP 1 lists Packaging Council members as sponsors. I had not expected this and
included it. PEP 13 lists the current council members by name; I describe the council only as a
role.

For "affected without a formal role" I searched for primary wording rather than relying on general
knowledge: PEP 387 (backwards compatibility), PEP 453 (`git grep -n -i redistributor $P -- 'peps/pep-0*.rst'`),
PEP 101 (release manager), and the PEP 1 sections *How to Teach This* and *Motivation*.

#### 5. Dated history of PEP 1

```
git -C data/peps log --format='%h %ad %s' --date=short $P -- peps/pep-0001.rst peps/pep-0001.txt pep-0001.txt pep-0001.rst
git -C data/peps log --follow --format='%h' $P -- peps/pep-0001.rst | wc -l     # 154, same as the path list
```

I read the diffs of the commits that look like process changes:

```
for c in c58d32c3 0d119b65 56904fc1 84fc526a 445a9e61 83687f6e a169cac7 b18ca66c b1e81ac1 593dc15c \
         30784d40 42303d9a 6967cb36 7eb1a2d8 8740ed37 73310d44 8122474f f6abb96c fcbc01ee; do
  git -C data/peps show --format='%H%n%ad%n%s' --date=iso $c -- pep-0001.txt peps/pep-0001.rst; done
```

To check when headers became required, I compared the preamble before and after candidate commits:

```
for c in 5d9da43a~1 5d9da43a b1e81ac1~1 b1e81ac1 75184447 c56c5c52~1 c56c5c52; do
  f=$(git -C data/peps ls-tree --name-only $c pep-0001.txt pep-0001.rst peps/pep-0001.rst | head -1)
  git -C data/peps show $c:$f | grep -nE '^\s+\*? ?(Discussions-To|Resolution|Post-History|Sponsor|BDFL-Delegate|PEP-Delegate|Status):'; done
```

Results: `Resolution` was introduced on 2010-04-30 (Standards Track only). `Discussions-To` lost its
optional `*` marker on 2022-02-22. `Post-History` was already non-optional in 2010, and only its
linking rule changed (2022-03-09). My first grep pattern did not match the indented header lines
and returned nothing; I fixed the regex. I also traced when venues first appear:
`git log -S'python-ideas'` gives 2010-03-05 and `-S'distutils-sig'` gives 2013-04-07.

#### 6. Repository moves (VCS and paths)

```
git -C data/peps log --format='%h %ad %s' --date=short $P -- pep-0512.txt peps/pep-0512.rst
git -C data/peps show 88131a0f          # "The peps repo has migrated!" 2016-06-15
git -C data/peps log --reverse --format='%h %ad %s' --date=short $P --grep='Merge pull request' | head -3
git -C data/peps show --stat 08d688fd | tail -3     # move into peps/, 678 files
git -C data/peps ls-tree --name-only $P peps/ | grep -c '\.txt$'     # 0
```

Quirk noted for the data engineer: the bulk rename `bb0e518e` has author date 2017-11-12 and its
revert `cf3bad5a` has 2017-11-11, so author dates are not monotonic. Also, `(#NNNNN)` in commit
subjects before 2016 are bugs.python.org issue numbers, not GitHub PRs.

#### 7. First appearance of new headers in other PEPs (detection hints)

```
for pat in '^Sponsor: ' '^PEP-Delegate: ' '^BDFL-Delegate: ' '^Discussions-To: .*discuss\.python\.org' '^Resolution: '; do
  git -C data/peps log --reverse --format='%h %ad %s' --date=short -G"$pat" $P -- <excluding PEP 1 and PEP 12> | head -2; done
```

Results: first `Sponsor:` 2019-03-29 (PEP 589), first `PEP-Delegate:` 2020-10-27 (PEP 641), first
`BDFL-Delegate:` 2012-05-06, first Discourse `Discussions-To` 2019-03-28 (PEP 570), first
`Resolution:` 2010-04-30/2010-07-14. These are only hints; the counts for the report must come from
the pipeline.

Every hash used in the timeline was checked to be an ancestor of the pinned commit:
`git merge-base --is-ancestor <c> $P`.

#### 8. External sources (fetched and read; listed in links file)

- BDFL resignation message (python-committers, 2018-07-12).
- Governance vote results post on discuss.python.org (2018-12-17).
- python-committers → Discourse announcement (2018-09-28). I treated it as a venue change for the
  committers' list only, because python-dev stayed in use until 2022.
- python-dev "Switching to Discourse" (2022-07-15), read via the Google Groups mirror. A search
  result pointed there first. I then read the official archive thread "Moving to Discourse"
  (2022-09-20) for the decision itself.
- Devguide pages *Communication channels* and *Changing Python*.
- SC acceptance posts for PEP 729 and PEP 772.
- SC repository and its *Standing Delegations* page. This page is on the default branch and has no
  dates, so I use it only for the current state, never for dates.

Dropped (could not verify, or the sources contradict the claim): a sponsor requirement before
2019; Resolution "becoming required" in 2022; the exact start date of the packaging standing
delegations.

#### 9. Split-date decision

Recommended: 2018-07-12 (end of BDFL; three-era variant with 2019-02-04), 2019-03-04 (sponsor
requirement, for participation metrics), 2022-09-20 (Discourse as the official venue). Rejected as
global splits: the GitHub move (a data-quality boundary rather than a governance change), the
Typing Council (one topic only), and the Packaging Council (too recent). Reasoning is in the
process-change timeline, section B.

### Part 3: tracing PEP 618

#### Choosing the PEP
- I read the headers of three post-2019 Final Standards Track candidates at the pinned commit:
  `git -C data/peps show af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58:peps/pep-0616.rst | sed -n 1,20p`
  (and the same for `pep-0618.rst` and `pep-0604.rst`).
- I listed each candidate's history:
  `git -C data/peps log af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58 --follow --format='%H %ad %s' --date=short -- peps/pep-0616.rst`
  (and the same for 618 and 604).
- Decision: PEP 618. It is the only one of the three with a `Resolution:` header. Its Accepted and Final
  commits are separate and only a week apart, and its reference implementation is one PR.
  PEP 616 has no `Resolution` and was marked Final only in 2022 (commit 4577e0d6…). PEP 604 has a
  replaced delegate and several PRs, and was marked Final only in 2024 (commit 908d90ab…).

#### PEP history
- I found the submission commit:
  `git -C data/peps log af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58 --diff-filter=A --format='%H %ad' -- pep-0618.rst peps/pep-0618.rst`
  → `11b2de41a7eeb64897494a781274099afcee1102` (2020-05-01). The file was added as `pep-0618.rst`
  at the top level and moved to `peps/` in 2023 (08d688fd…), so `--follow` is needed.
- I extracted the header changes per commit:
  `git -C data/peps show <hash> | grep -E '^[-+](Status|Resolution|BDFL|Post-History|Discussions)'`
  for 11b2de41 (Draft), 17a0d398 (Post-History 01-May), 7a94c3e3 (BDFL-Delegate added),
  f95ed1c2 (Accepted + Resolution + 16-Jun-2020), 77462fe1 (Final).
- I looked up the PR metadata (author, merger, merge time) through the public GitHub REST API with
  `curl -s https://api.github.com/repos/python/peps/pulls/<n>` for #1389, #1399, #1429, #1435 and #1458.
  The submission PR was merged by a core developer. The later PRs were merged by the core developer
  who became the delegate.
- Note: the `Created:` header in the first commit reads 30-Apr-2020. At the pinned commit it reads
  01-May-2020. I use the commit date for the submission stage.

#### Discussion and decision
- The PEP itself links the original idea (python-ideas message 6GFUADSQ…) and the Resolution
  (python-dev message NLWB7FVJ…). I fetched both to confirm the dates (2020-04-20 and 2020-06-16)
  and the acceptance wording.
- The `Post-History` dates have no links. A web search for "PEP 618" "Add Optional Length-Checking To zip"
  turned up the python-ideas thread ZBB5L2I4… (first draft, 2020-05-01) and the python-dev thread
  6HTDN4L5… (second draft, 2020-05-10). I fetched the first message of each to check the author and date.
- Dead end: I searched for a separate "third draft" announcement for 16-Jun-2020 and found none.
  16-Jun-2020 matches the acceptance message itself, so I do not claim a third discussion thread.
- I found no Steering Council issue for the delegation. The only evidence is the delegate's own
  statement in the acceptance message, and I cite it as such.

#### Implementation and release
- The PEP links CPython PR #20921. I queried the API for PR details, reviews and comments:
  `curl -s https://api.github.com/repos/python/cpython/pulls/20921`, `.../pulls/20921/reviews` and
  `.../issues/20921/comments`. The PR was opened by the delegate from the author's branch.
  Another core developer requested changes, then approved and merged it. The merge commit is
  `310f6aa7db8dd48952ed718111ce0f016b1c8ef9`.
- I located the migrated bpo issues with the GitHub search API (`"bpo-40636"`, "Provide a strict form of zip"):
  bpo-40353 → gh-84533 and bpo-40636 → gh-84816. The gh-84816 header lists PRs 20118, 20124,
  20921, 20961 and 24109. I checked each one through the API.
- I confirmed that the commit is in the first 3.10 pre-release and not in 3.9:
  `curl -s https://api.github.com/repos/python/cpython/compare/v3.10.0a1...310f6aa7…` → `behind`
  (an ancestor of the tag). The same comparison against `v3.9.0` → `diverged`.
- Changelog: the 3.10 changelog page is too long to read in one pass through the web reader. I
  downloaded it with curl into a scratch folder outside the repo and grepped for `40636`. The entry is
  at line 7427, inside `<section id="python-3-10-0-alpha-1">` (starting at line 7274, "Release date: 2020-10-05").
- What's New: the PEP 618 entry is under `#other-language-changes`. That page has no PEP 618-specific
  anchor, so I link the section.
- I took the 3.10 release manager and dates from PEP 619 at the pinned commit (L22-L24, L45, L59), and
  the 3.9 feature freeze from PEP 596 (L54-L55).
- Follow-up: What's New in 3.14 (`#built-ins`) records `map(strict=)` (gh-119793, PR #120471). This
  matches PEP 618's "Add A Similar Feature to map" section.

#### Process comparison
- I cited PEP 1 and PEP 13 with `?plain=1#Lx-Ly` permalinks at the pinned commit. The rendered page
  cannot show line numbers, so I checked every range against
  `https://raw.githubusercontent.com/python/peps/af21ad1e…/peps/pep-0001.rst` with `sed -n`.
- PEP 1 at the pinned commit is the post-2022 text (Discourse venues). To avoid judging a 2020 case
  by 2022 rules, I compared it with the PEP 1 version from June 2020:
  `git -C data/peps show $(git -C data/peps log af21ad1e… --before=2020-06-16 -1 --format=%H -- pep-0001.txt):pep-0001.txt`.
  That version still names python-ideas/python-dev and "BDFL-Delegate". I cite the two commits that
  changed this (a169cac7…, 2020-10; b18ca66c…, 2022-09) instead of linking an old blob.

#### Link check
- I fetched every URL in the Part 3 draft and checked the claimed evidence on the page. I also ran a
  loop of `curl -s -o /dev/null -w '%{http_code}' -L <url>` over all URLs, and all returned 200.
- Roles only: the text names roles (author, sponsor, PEP-Delegate, reviewing core developer, release
  manager, idea originator), not people.

### Independent audit of the numbers

Before writing Part 2 I checked the pipeline output without using the pipeline's own code.

- Hand spot-checks: 22 PEPs (about 50 field comparisons) chosen to cover early PEPs, every
  final status, multi-author PEPs and renamed/moved files. For each I read the raw header with
  `git -C data/peps show af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58:peps/pep-NNNN.rst | head -40`
  and the history with
  `git -C data/peps log af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58 --follow --format='%H %cI %s' -- peps/pep-NNNN.rst`.
  Status, Type, Created and authors matched everywhere.
- Independent recount: file counts with `git ls-tree -r --name-only <PIN> peps/`, status counts
  from the raw `Status:` lines, and a separate script that links each PEP's history by the
  number in its file name. Status counts, the decided total, the number of distinct authors and
  the Gini coefficient matched; so did the Rejected and Withdrawn medians.
- Every cleaning-rule count I could recount from the raw files matched the count in the
  generated cleaning log.
- Determinism: two clean runs gave byte-identical output except a matplotlib font cache file.

The audit found 12 defects, all in history-derived values: Active→Final housekeeping relabels
counted as acceptances (the most important one, it lowered the acceptance median), era
assignment by UTC date (PEP 572's acceptance fell into the interregnum), a header parser that
stopped at the first non-header line (PEPs 250 and 357), out-of-order version histories from
`--topo-order` (PEPs 404 and 418, plus the 404/405 content swap), era totals that dropped PEPs
decided at their first commit, a "new author" share that was 100% for the first group by
construction, a Resolution date earlier than Created (PEP 820, a typo in the source), spelling
merges not fully logged, a first-commit-status count that mixed in never-changed Drafts, two
wrong config comments, e-mail rules counted only for `Author`, and the font cache inside
`output/`. I also noticed that PEPs 313 and 3117 read as joke PEPs while counted as Rejected.
The fixes are described in the next entry.

### Fixes after an independent audit of the history-derived numbers

An independent audit re-derived the numbers by hand and found twelve problems in the numbers
that come from the history. I fixed all of them, added regression tests and re-ran everything.

- **Active -> Final relabels (35 PEPs).** Release schedules, election PEPs and Py3k plans were
  Active for years and then moved to Final in housekeeping commits (e.g. 3cad6227 in 2012,
  5bdec964 in 2023). My code took the relabel as the acceptance. I chose to keep them as Final
  in all outcome counts, flag them (`history_active_to_final_relabel`, 35) and exclude them
  from every time-to-decision measure (`time_active_to_final_relabel_excluded`). Dating them
  from when they became Active would mix "document published" with "proposal accepted".
  The era decision table shows them in an `active_relabels` column. I also added a
  Standards-Track-only time measure.
- **Era assignment and time zones.** I had converted every commit time to a UTC date. The
  acceptance of PEP 572 was committed on 2018-07-11 17:54 -0700, before the resignation, but
  it is 2018-07-12 in UTC and fell into the interregnum. All commit dates are now the
  calendar date in the time zone git recorded with the commit (`%cI`/`%aI`, what
  `git log --date=short` shows). Eras with fewer than 20 decisions (only the interregnum: 9
  decisions, 7 of them the governance vote) now report counts only, with rates and medians
  left blank (`analysis_small_era_counts_only`).
- **Preamble parser.** Old revisions contain `Version $Revision$` (no colon, PEP 250) and
  `Last Modified: $Date$` (two-word name, PEP 357). The parser stopped at those lines, lost the
  Status and wrongly dated both decisions to the first commit. Non-header lines inside the
  preamble are now skipped and counted (`headers_non_header_lines_skipped`, 6 lines), and
  header names may have two words. `status_history_unusable` went from 22 to 7 versions.
- **Order of history.** `--topo-order` (needed for rename tracking) lists old parallel
  Mercurial branches one after the other, so status paths of 10 PEPs were not in date order.
  Each PEP's versions are now sorted by committer timestamp
  (`history_topo_order_differs_from_dates` = 10; check `history_non_chronological_status_path`
  = 0). One PEP (477) still has local dates that go back one day between consecutive commits
  made in different time zones; it is listed in `history_local_dates_out_of_order`.
- **Swapped files.** Commit f15f4394 ("swap PEPs 404 and 405", 2011) exchanged the content of
  two files without a rename, so PEP 404 inherited the venv PEP's history. `config.FILE_SWAPS`
  now re-attributes the older history of both paths; PEP 404's decision is 2011-11-09 instead
  of a 2016 formatting commit.
- **Era totals.** The era decision table dropped the PEPs decided in their first commit (581
  against 593). Outcome columns now count every decided PEP (348 + 9 + 236 = 593). Only the
  time columns leave those PEPs out.
- **"New author" share.** The old per-group share was 100% for the first group by
  construction. It is replaced by `debut_peps_pct`, defined per PEP: at least one author has
  no earlier PEP (by Created, then number). `by_year` has debut counts per year.
- **PEP 820** has a Resolution date (2025-04-23) before its Created date (2025-12-19), a year
  typo in the source. It is now logged (`dates_resolution_before_created`) and excluded from
  both resolution measures (`time.resolution_vs_commit.n` 70 -> 69).
- **Spelling merges.** The log now lists every written name folded into another
  (`people_spellings_merged` = 3: two by folding case/accents, one by e-mail).
- **Status at first commit.** I split the rule into 28 non-draft PEPs
  (`history_status_at_first_commit`) and 54 Drafts that never changed
  (`history_draft_never_changed`).
- **Address rules** now count every people header (Author, Sponsor, both delegate headers):
  1291 entries with an address, 49 obfuscated, with the count per header in the records.
- **Matplotlib cache** moved from `output/.cache` to `.cache/matplotlib` (git-ignored), so
  every file in `output/` is byte-identical between runs.
- **Config comments.** The pinned commit time is now given as recorded
  (2026-11-23 23:38:01 +0200 = 21:38:01 UTC), and the initial commit is described as 6 files,
  5 of them PEPs.
- **Joke PEPs.** I read PEP 313 (Roman numeral literals) and PEP 3117 (postfix type
  declarations) at the pinned commit. Both were created on 1 April and are jokes by their own
  text: PEP 313 was rejected because nobody could agree "whether nine should be represented
  as IX ... or VIIII", and PEP 3117 justifies itself with the "PSU" and Perl 6. They keep
  their official status Rejected in all counts. A flagged rule (`analysis_likely_joke_peps`)
  and a no-rate variant without them were added (34.6% -> 34.3%).
- Also added: right-censoring bounds per creation group (`no_pct_if_open_all_yes` /
  `_all_no`, i.e. the no-rate if every open PEP ended as yes or as no).

Effect on the headline numbers:
- The Accepted/Final median from Created to the decision commit went from 174 to 147 days
  (n 382 -> 349).
- BDFL-era Accepted/Final went from 149 to 116 days, SC-era from 194.5 to 170 days.
- All-decided went from 234 to 208.5 days.
- The outcome counts did not change.

Verification after the fixes:

```sh
uv run ruff format --check .                     # all files formatted
uv run ruff check .                              # All checks passed!
env -u PYTHONPATH uv run pytest -q               # 60 passed
for i in 1 2; do rm -rf output .cache && env -u PYTHONPATH uv run pep-analysis all >/dev/null \
  && (cd output && find . -type f | sort | xargs sha256sum) > data/run$i.sha; done
diff data/run1.sha data/run2.sha                 # no output: all 39 files identical
```

### Part 2 write-up, Part 4 interpretation and README (2026-11-25)

- I regenerated everything first so that the text is written against the final output:
  `uv run pep-analysis all`, then listed every key with
  `python3 -c "import json; [print(k, v) for k, v in json.load(open('output/numbers.json')).items()]"`.
- **Part 2.** I wrote the method (what is read at the pinned commit and how, the definition of
  the decision date, eras by decision date, splits by `Created`, denominators) and sections
  2.1–2.7. Whole tables are copied with `<!-- table:NAME -->` blocks and filled by
  `uv run pep-analysis verify-report --fix`; every inline number carries its `numbers.json` key.
  There is no generated table for the cleaning rules, so I wrote a summary table with each count
  tagged inline and pointed to `output/cleaning_log.md` and `output/excluded_records.csv` for the
  full lists.
- **Charts.** `output/` is not committed, so embedded images would be broken on GitHub. I refer
  to each chart by its path (`output/charts/*.png`) with a one-line caption instead of using
  Markdown image links.
- **Spot-checks.** The audit's spot-check table was made before the fixes, so I re-read the
  pipeline values from `output/intermediate/peps.json` for every PEP in it and re-checked the
  affected ones against the raw history:
  `git -C data/peps show -s --format='%H %cI %aI %s' 5612dc3c 1a638d1d 9fab3b64 8846efd6 768662f9 0c87b5a0`
  and, for PEP 404, `git -C data/peps log af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58 --format='%h %cI %s' -- pep-0405.txt`
  plus `git -C data/peps show 0c3b3b07:pep-0405.txt | grep Status`. PEPs 250, 357, 404, 418 and
  572 now match the raw history. Because dates are now local commit dates, PEP 622's decision
  reads 2020-10-01 and PEP 484's 2015-05-22 (the audit had UTC dates); both agree with the raw
  `%cI` timestamps. One correction to the audit notes: today's PEP 404 text first entered the
  repository in `0c3b3b07`, not in the follow-up commit `13fec55f`.
- **Numbers that changed after the fixes.** In the "least trusted" list I replaced every old
  value with the current key (e.g. Accepted/Final median 147 instead of 174, BDFL/SC era 116/170,
  `Created` after first commit 16 instead of 22, resolution check 57 of 69) and added the
  right-censoring bounds that the pipeline now produces.
- **Part 4.** I checked the reason for the 2018 change in the primary source before using it:
  `curl -s https://mail.python.org/pipermail/python-committers/2018-July/005664.html` into a
  scratch folder outside the repository. The message opens with PEP 572. I also read the sponsor
  commit (`git -C data/peps show c58d32c3`) to quote its own description of the sponsor role.
  Every claim in Part 4 links to a section of Parts 1–3 or to one of these two sources.
- Decision: I do not claim that the Steering Council made decisions faster or more permissive.
  The cohort "no" rates have overlapping censoring bounds and the era timing depends on
  record-keeping, so I say so in 4.4 and 4.5.
- **README.** Rewritten as the front page: what the project is, findings with numbers taken from
  the same keys as the report, pinned commit, toolchain table, run and check commands, repository
  map. `verify-report` only checks `docs/report.md`; I tagged the README numbers the same way
  and checked them once with `report_check.check_report(Path('README.md'), ...)` (11 numbers,
  0 errors).
- **Links.** I compared every URL in the report and README with `docs/links.md` (normalising
  `?plain=1` and `#L` anchors) and added the missing spot-check permalinks and commits. I checked
  that every linked python/peps commit is an ancestor of the pinned commit with
  `git merge-base --is-ancestor <hash> af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58`.
- Checks: `uv run pep-analysis verify-report` → 244 inline numbers and 13 tables OK;
  `uv run ruff format --check .`, `uv run ruff check .` clean; `uv run pytest -q` → 60 passed.

### Link review and fixes

I extracted every URL from `docs/report.md`, `README.md` and `docs/process-changes.md` and
checked each one: HTTP status with `curl -sIL`, python/peps paths with
`git -C data/peps cat-file -e af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58:<path>`, commits with
`git -C data/peps merge-base --is-ancestor <hash> af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58`,
and every `?plain=1#Lx-Ly` anchor with `git show <PIN>:<path> | sed -n 'x,yp'`.

What I found and changed:

- 18 rows in `docs/links.md` had no access date (two cells instead of three); fixed.
- Several anchors did not match the line numbers in their link text (PEP 13 L186-L311,
  L291-L293; PEP 772 L110-L117, L203-L212; PEP 1 L172-L174, L392-L394). I aligned the
  anchors with the cited text. The PEP 101 citation for release managers now starts at the
  Abstract (L13-L32), because L28-L32 alone does not say what a release manager does.
- Links whose text named several line ranges only linked the last range; each range is now its
  own link.
- One sentence said the sponsor "is consulted before a PEP-Delegate is appointed"; PEP 1
  L365-L368 only says the sponsor must be notified, so I reworded it.
- Places that said "see `docs/links.md`" for key evidence (the BDFL resignation, devguide pages,
  the Steering Council acceptance posts, the 2022 Discourse messages) now link the source
  directly, so every claim can be followed from the text.
- The timeline used a `C/<hash>` shorthand; commits are now real links to their GitHub pages.
- The Steering Council *Standing Delegations* page is unversioned, so I linked it at its latest
  commit (`ce5245d7`) instead of `main`.
- Every URL in the report, README and timeline is now in `docs/links.md`, including each
  line-anchored permalink (a separate table at the end), with access date and use.

### Additions for the report

While writing the report I needed a few more numbers and a generated spot-check table:

- **Backlog in the Steering Council era.** `era_decisions.steering_council.created_in_bdfl_era.*`
  counts SC-era decisions on PEPs created before 2018-07-12, overall and by outcome. 43 of the
  236 SC-era decisions (18.2%) are such PEPs, and so are 13 of the 31 withdrawals (41.9%).
- **Age of open PEPs.** `open.age_days.{Draft,Deferred}.*` measures age from Created to the
  pinned commit's own date (2026-11-23, stored in `output/intermediate/meta.json`), never to
  the day the code runs. The median Draft is 435.5 days old; the median Deferred PEP is
  5658 days old.
- **No-delegate share.** Each decision era now has `no_delegate_pct`: the share of decided
  PEPs naming no PEP-/BDFL-Delegate (88.2% under the BDFL, 71.6% under the SC).
- **Sponsors on debut PEPs.** The creation-group tables gained `debut_peps` and
  `debut_sponsor_pct`. Before the sponsor rule 0.6% of debut PEPs named a sponsor; after it,
  63.5%.
- **Spot-check table.** `output/tables/spot_checks.md` lists the pipeline values (status,
  type, Created, first commit, decision commit date and hash, era, Final date, number of
  authors, flags) for the fixed PEP list `config.SPOT_CHECK_PEPS`. This lets the report embed
  it in a `<!-- table:spot_checks -->` block that `verify-report` checks.
- **`verify-report`** now checks `README.md` as well as `docs/report.md`
  (`config.CHECKED_DOCUMENTS`), with the same convention.
- **Ruff and Markdown.** Ruff 0.17 also picks up Markdown files when given `.`. I restricted
  it to Python (`include = ["*.py", "*.pyi", "pyproject.toml"]`) so the quality checks never
  touch the documents.

Checks:
- `uv run ruff format --check .` and `uv run ruff check .`: clean.
- `env -u PYTHONPATH uv run pytest -q`: 63 passed.
- Two runs from `rm -rf output .cache`: all 44 output files byte-identical.
- `verify-report` now flags four report tables (`eras_by_decision`, `eras_by_created`,
  `sponsor_rule_split`, `venue_split`) because they gained columns. `verify-report --fix`
  refreshes them.

### Report update for the new pipeline outputs (2026-11-25)

- Re-ran `uv run pep-analysis all` and `uv run pep-analysis verify-report --fix`, which
  refreshed the four split tables that gained columns.
- §2.6 now embeds the generated `spot_checks` table for the pipeline side and keeps a separate
  table of raw git values, commands and permalinks. I added raw checks for the two new rows:
  `git -C data/peps show -s --format='%H %cI %s' 8901a861 f95ed1c2 77462fe1` and the PEP 13
  header and status history. PEP 13 has 0 authors (its `Author` is a group) and its record is
  dated to the 2018-08-25 placeholder commit in the interregnum; I explain both in a footnote.
  I also added a footnote on PEP 618's Final date: the pipeline uses the committer's local date
  (2020-06-23), while the Part 3 table uses UTC (2020-06-24).
- I replaced the places where I had used words instead of numbers with the new keys: share of
  decisions with no named delegate per era, SC-era decisions on BDFL-era PEPs (backlog), open
  Draft/Deferred ages (new `open_ages` table in §2.1) and the sponsor share among debut PEPs.
- I registered the one new commit link (8901a861) in `docs/links.md`.
- Checks: `uv run pep-analysis verify-report` → report 272 numbers and 15 tables OK, README 11
  numbers OK; Ruff format and lint clean.

## 2026-11-26

### Clean-container run of the README

- Static checks on every file that will be committed (`git ls-files -co --exclude-standard`):
  no CRLF, no BOM, final newline everywhere; `git check-ignore -v` confirms `data/`, `output/`,
  `.cache/`, `.venv/`, `__pycache__/`, `.ruff_cache/`, `.pytest_cache/`, `build/`, `dist/` are
  ignored; `uv lock --check` passes; Ruff format and lint clean; `uv run pytest` 63 passed.
- The working copy is on a Windows drive, where every file shows mode 777. The repository has
  `core.fileMode=false`, and I checked in a throw-away repository that `git add` then records
  new files as 100644, so no file will be committed as executable.
- Writes outside the repository: I copied the files into a fresh `git init` directory, set
  `HOME` to an empty directory and ran `uv run pep-analysis all` and `verify-report`. Afterwards
  the new `HOME` only held `.cache/uv` and `.local/share/uv/python` (uv's own cache and the
  interpreter it manages), and outside `HOME` only uv's lock file `/tmp/uv-<hash>.lock`
  appeared. `output/numbers.json` had the same SHA-256 as my working copy
  (`1de76798...07f86f2`), and the tables, charts, cleaning log and excluded records matched too.
- Container: `ubuntu:24.04` (now 24.04.5), `apt-get install git` (1:2.43.0-1ubuntu7.4, which
  brings `ca-certificates`), uv 0.13.10 from `https://astral.sh/uv/0.13.10/install.sh` run as an
  ordinary user, and curl removed again after that. No Python was installed. As that user I
  cloned a repository holding only the files to be committed and ran the README commands
  exactly as written: `uv run pep-analysis all`, `verify-report` (report 272 numbers and
  15 tables OK, README 11 OK), `ruff format --check .`, `ruff check .`, `pytest` (63 passed).
  `git status` stayed clean. I then deleted `data/`, `output/` and `.cache/` and ran everything
  again on a fresh clone of python/peps; `numbers.json` was byte-identical both times and
  identical to the local file.
- README: the distribution line said 24.04.3, but the current container image is 24.04.5, so I
  now write "Ubuntu 24.04 LTS" and name both point releases. I added the Ubuntu package version
  of git, and I now say that git and uv must be on `PATH` and where to get them.

### Correcting two claims: delegate share and the Withdrawn status

Re-reading Parts 2 and 4 against the sources, I found two claims that were wrong.

- **Delegate share by era measured the header, not governance.** I had written that delegation
  more than doubled after the Steering Council took over (BDFL era 11.8% vs council 28.4%). But
  the `BDFL-Delegate:` header was only added to PEP 1 on 2012-05-05 (fcbc01ee, process-change
  row 8) and first used on 2012-05-06 for PEP 3151 (ddc930b4), so most of the BDFL era could not
  show a delegate at all. I added `DELEGATE_HEADER_DATE = 2012-05-06` to `config.py` and a
  table `delegate_by_period` that splits the BDFL era at that date (rule
  `analysis_delegate_header_split`). I recounted it from `output/intermediate/peps.json` with a
  separate script (decided PEPs by decision date, delegate = either delegate header) and got the
  same values as the pipeline:
  - BDFL era before the header: 1 of 221 decisions named a delegate (0.5%).
  - BDFL era after the header: 40 of 127 (31.5%).
  - Interregnum: 0 of 9, counts only.
  - Steering Council: 67 of 236 (28.4%).

  So delegation started under the BDFL in 2012 and the council kept about the same rate. I
  rewrote §2.4(a), added §2.7 item 10 and changed §4.1, §4.4 (table row and closing paragraph),
  §4.5, §4.6 and the README bullet.
- **Withdrawn was used before PEP 1 listed it.** I had written that Withdrawn "did not exist
  before 2007". The PEP 1 commit of 2007-06-19 is titled "Add the missing 'Withdrawn' status as
  acceptable" (`git -C data/peps show -s --format='%H %aI %s' 7eb1a2d8`), which already suggests
  it was in use. Scanning the status paths for the first `Withdrawn` gave PEP 346 on
  2005-05-28, and 14 PEPs became Withdrawn before PEP 1 listed it. The flag is now relative to
  that first use and the rule is renamed `analysis_rejected_before_first_withdrawn_use`: only 12
  rejections were decided before 2005-05-28, so early relabelling explains little of the drop in
  the rejection share. The old count (53 rejections before 2007-06-19) is kept as context in
  `withdrawn.rejected_before_pep1_listing`. I rewrote §2.5, §2.7 item 4, §4.4, §4.5 and row 4 of
  `docs/process-changes.md`.

Checks:
- `uv run ruff format --check .` and `uv run ruff check .`: clean.
- `env -u PYTHONPATH uv run pytest -q`: 65 passed (new tests for both computations).
- Two runs from `rm -rf output .cache`: all 46 output files byte-identical.
- `uv run pep-analysis verify-report`: 0 errors in the report and the README.

### Final local run before the first commit

I ran the whole README sequence once more on my machine before committing, from the repository
directory (`env -u PYTHONPATH` because my shell sets `PYTHONPATH` for an unrelated project):

- `git --version` → 2.43.0; `uv --version` → 0.13.10.
- `env -u PYTHONPATH uv run pep-analysis all` → pinned commit
  `af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58` verified, 748 PEPs extracted, 789 numbers written to
  `output/numbers.json`, 6 charts written.
- `env -u PYTHONPATH uv run pep-analysis verify-report` → report 287 inline numbers and
  16 tables OK, README 11 numbers OK, exit code 0.
- `uv run ruff format --check .` → 20 files already formatted; `uv run ruff check .` → all
  checks passed; `uv run pytest` → 65 passed.
- `git status --porcelain --untracked-files=all` → the 32 project files are listed as untracked;
  nothing from `data/`, `output/`, `.cache/` or `.venv/` shows up.
