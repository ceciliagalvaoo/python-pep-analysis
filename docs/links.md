# Links

Every external source used in this project, with the date I accessed it and what I used it
for. Links to files of python/peps are permalinks to the pinned commit (one deliberately
historical version of PEP 1, at commit `307dda38`, is marked as such); commits listed here
were read in the local clone (`git show <hash>`), which holds the same objects.

| URL | Accessed | Used for |
|---|---|---|
| https://github.com/python/peps | 2026-11-25 | Repository studied; cloned into `data/peps` by `uv run pep-analysis fetch` |
| https://github.com/python/peps/commit/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58 | 2026-11-25 | Pinned snapshot (head of `main` when the work started) |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst | 2026-11-25 | PEP 1: statuses, headers, roles; source of the status list used in normalisation |
| https://github.com/python/peps/commit/0e1ff61791ca26f47fa730e7cfc28e2bdc5b2443 | 2026-11-25 | PEP 0 of 2000 lists "Incomplete PEPs" under status D (Draft); justifies mapping historic "Incomplete" to Draft |
| https://github.com/python/peps/commit/7eb1a2d8bb33e2740fc67d94bd7d79bdaaec60d7 | 2026-11-25 | Withdrawn status added to PEP 1 (2007-06-19); flag for early rejections |
| https://github.com/python/peps/commit/5d9da43a0aa5a52f3ce5bc22f7b2e5a936539e0e | 2026-11-25 | Resolution header introduced (2010-04-30) |
| https://github.com/python/peps/commit/8740ed374690706f4240b4637977e0f85bc55521 | 2026-11-25 | "Replaced" renamed "Superseded" (2011-03-04); status synonym rule |
| https://github.com/python/peps/commit/bb0e518ed3b39bc0bf01c1f2761c37fb2b6876bb | 2026-11-25 | Bulk .txt to .rst rename (2017), history quirk |
| https://github.com/python/peps/commit/cf3bad5ab34381fd5c57787c9716be22f7805414 | 2026-11-25 | Revert of the bulk rename (2017), history quirk |
| https://github.com/python/peps/commit/83687f6ee354a6feac2f1ddc7a0f27fd8bbe65ef | 2026-11-25 | PEP 1 rewritten for the Steering Council (2019-02-21); era boundary context |
| https://github.com/python/peps/commit/c58d32c33bd06eb386d3f33963a1434510528f68 | 2026-11-25 | Sponsor requirement (2019-03-04); participation split date; Part 4.2/4.4: quoted for the sponsor role ("somewhat acting like mentor", readiness for submission) |
| https://github.com/python/peps/commit/b1e81ac1dc83b8d2d1943542010e15f9d57c3b80 | 2026-11-25 | Discussions-To becomes required (2022-02-22); venue split date |
| https://github.com/python/peps/commit/b18ca66cb5bcbad28b938752fc650839a1cce63d | 2026-11-25 | Discourse becomes the preferred venue (2022-09-20); venue split date |
| https://github.com/python/peps/commit/c56c5c526b070b2be981e9a257347a048f8fcc35 | 2026-11-25 | Resolution link text may carry the decision date (2024-10-16) |
| https://github.com/python/peps/commit/08d688fdcafc1557bf7fc53573e5c84b31b78b5d | 2026-11-25 | Move of all PEPs into `peps/` (2023-09-09), history quirk |
| https://github.com/python/peps/commit/5bd92c746b7a338afc841e5a996ebe383f3d5e32 | 2026-11-25 | Governance PEPs 8010-8016 decided in one commit (2018-12-17); flagged in the analysis |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst | 2026-11-25 | PEP 13: BDFL governance "until July 2018"; Steering Council |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-8100.rst | 2026-11-25 | First Steering Council election (vote closed 2019-02-04) |
| https://mail.python.org/pipermail/python-committers/2018-July/005664.html | 2026-11-25 | BDFL resignation message ("Transfer of power", 2018-07-12): no successor appointed, committers to decide the new model. Split date 2018-07-12; Part 4.4: quoted for why governance changed (PEP 572 named as the trigger) |
| https://discuss.python.org/t/python-governance-vote-december-2018-results/546 | 2026-11-25 | Result of the December 2018 governance vote (PEP 8016 Condorcet winner, posted 2018-12-17 by the election supervisor). Linked from PEP 13 and PEP 8016 |
| https://mail.python.org/pipermail/python-committers/2018-September/006187.html | 2026-11-25 | 2018-09-28 announcement that python-committers moves to discuss.python.org, and the (unrealised for python-dev) plan to archive other lists by end of 2018 |
| https://groups.google.com/g/dev-python/c/IAPcpN_UpuM | 2026-11-25 | Mirror of the python-dev message "Switching to Discourse" (2022-07-15), in which the SC proposes moving from python-dev to discuss.python.org, starting with PEP announcements |
| https://mail.python.org/archives/list/python-dev@python.org/thread/NS5C6EPMNEUH7X64SSBAUKUDCWYHZGUT | 2026-11-25 | python-dev message "Moving to Discourse" (2022-09-20): the SC decided to switch; links python/peps PR 2775 and devguide PR 945. Split date 2022-09-20 |
| https://devguide.python.org/developer-workflow/communication-channels/ | 2026-11-25 | Current venues: Discourse primary; python-dev and python-ideas "superseded" by Discourse categories |
| https://devguide.python.org/developer-workflow/lang-changes/ | 2026-11-25 | Devguide guidance on language changes: ideas go to the Discourse Ideas category first; sponsor from the core team; "most proposed changes to Python are rejected" |
| https://discuss.python.org/t/pep-729-typing-governance-process/35362/12 | 2026-11-25 | SC acceptance of PEP 729 (Typing Council), 2023-11-20 |
| https://discuss.python.org/t/pep-772-packaging-council-governance-process-round-3/100181/118 | 2026-11-25 | SC acceptance of PEP 772 (Packaging Council), 2026-04-16, "final step in the special approval process" after the PSF Board and PyPA |
| https://github.com/python/steering-council | 2026-11-25 | Purpose of the SC repository (activity updates, process); pointer to the Standing Delegations document |
| https://github.com/python/steering-council/blob/ce5245d70158de6b1061ce093f30e5431ec7d1dc/process/standing-delegations.md | 2026-11-25 | Current standing delegations: packaging PEPs → Packaging Council; typing PEPs still decided by the SC after Typing Council consultation; C API WG and Docs Editorial Board hold no standing PEP delegation. Unversioned page with no dates |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001/process_flow.svg | 2026-11-25 | Status transition diagram (arrows extracted) |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-8000.rst | 2026-11-25 | Overview of the 2018 governance selection |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-8001.rst | 2026-11-25 | Governance vote window (2018-12-01 → 2018-12-16) |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-8016.rst | 2026-11-25 | Acceptance on 2018-12-17 |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0729.rst | 2026-11-25 | Typing Council |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst | 2026-11-25 | Packaging Council |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0609.rst | 2026-11-25 | PyPA governance; packaging standing delegations (June 2020) |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0731.rst | 2026-11-25 | C API Working Group (existence only) |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0732.rst | 2026-11-25 | Documentation Editorial Board (existence only) |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0512.rst | 2026-11-25 | Migration of the peps repo from hg.python.org to GitHub |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0387.rst | 2026-11-25 | Backwards compatibility policy (affected users) |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0453.rst | 2026-11-25 | Example of a PEP addressing redistributors |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0101.rst | 2026-11-25 | Release manager role |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0401.rst | 2026-11-25 | The only `April Fool!` status |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/pep_sphinx_extensions/pep_zero_generator/constants.py | 2026-11-25 | Valid status/type values; special status mapping |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/pep_sphinx_extensions/pep_processor/transforms/pep_headers.py | 2026-11-25 | One-line status glosses rendered on peps.python.org |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/.github/CODEOWNERS | 2026-11-25 | Authors and sponsors as code owners |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/.github/PULL_REQUEST_TEMPLATE/Mark%20a%20PEP%20as%20Final.md | 2026-11-25 | Checklist for marking a PEP Final |
| https://docs.python.org/3.10/whatsnew/3.10.html#other-language-changes | 2026-11-25 | Part 3 stage 7b: What's New in 3.10 entry for PEP 618 |
| https://docs.python.org/3.10/whatsnew/changelog.html#python-3-10-0-alpha-1 | 2026-11-25 | Part 3 stage 7a: 3.10.0a1 changelog section containing the bpo-40636 entry |
| https://docs.python.org/3.14/whatsnew/3.14.html#built-ins | 2026-11-25 | Part 3 stage 8b: What's New in 3.14 entry for map(strict=) |
| https://github.com/python/cpython/commit/310f6aa7db8dd48952ed718111ce0f016b1c8ef9 | 2026-11-25 | Part 3 stage 6a: squash merge commit adding strict to zip() |
| https://github.com/python/cpython/issues/119793 | 2026-11-25 | Part 3 stage 8b: map() strict issue citing the zip() precedent |
| https://github.com/python/cpython/issues/84533 | 2026-11-25 | Part 3 stage 1b: migrated bpo-40353, pre-PEP feature request by the future author, closed as duplicate of bpo-40636 |
| https://github.com/python/cpython/issues/84816 | 2026-11-25 | Part 3 stages 3c/5b: migrated bpo-40636 tracking issue; lists PRs 20118, 20124, 20921, 20961, 24109; closed 2020-06-24 |
| https://github.com/python/cpython/pull/120471 | 2026-11-25 | Part 3 stage 8b: map() strict implementation PR |
| https://github.com/python/cpython/pull/20921 | 2026-11-25 | Part 3 stage 6a: implementation PR (bpo-40636: PEP 618 implementation), reviews, 'unusual workflow' comment |
| https://github.com/python/cpython/pull/20961 | 2026-11-25 | Part 3 stage 6b: documentation PR (functions.rst, whatsnew/3.10.rst) |
| https://github.com/python/cpython/pull/24109 | 2026-11-25 | Part 3 stage 8a: follow-up test fix under bpo-40636 |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L120-L157 | 2026-11-25 | Part 3 comparison: PEP 1 'Start with an idea for Python' |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L126-L127 | 2026-11-25 | Part 3 comparison: PEP 1, most enhancements don't need a PEP |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L160-L180 | 2026-11-25 | Part 3 comparison: PEP 1 'Finding a sponsor' |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L183-L190 | 2026-11-25 | Part 3 comparison: PEP 1 'Submitting a PEP' |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L270-L328 | 2026-11-25 | Part 3 comparison: PEP 1 'Discussing a PEP' (Discussions-To, Post-History) |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L346-L351 | 2026-11-25 | Part 3 comparison: PEP 1, final authority and PEP-Delegate offer |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L357-L363 | 2026-11-25 | Part 3 comparison: PEP 1, BDFL-Delegate as deprecated alias |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L365-L374 | 2026-11-25 | Part 3 comparison: PEP 1, self-nomination and SC approval |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L373-L381 | 2026-11-25 | Part 3 comparison: PEP 1, reasons to decline a delegate (conflict of interest) |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L412-L414 | 2026-11-25 | Part 3 comparison: PEP 1, where resolutions are announced |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L416-L418 | 2026-11-25 | Part 3 comparison: PEP 1, definition of Final |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L446-L449 | 2026-11-25 | Part 3 comparison: PEP 1, Resolution header requirement |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L67-L80 | 2026-11-25 | Part 3 comparison: PEP 13 Steering Council powers (accept/reject, delegate) |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0596.rst?plain=1#L54-L55 | 2026-11-25 | Part 3 stage 3d: 3.9.0 beta 1 (feature freeze) date 2020-05-18 |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0604.rst | 2026-11-25 | Part 3 candidate comparison: PEP 604 headers |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0616.rst | 2026-11-25 | Part 3 candidate comparison: PEP 616 headers |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0618.rst | 2026-11-25 | Part 3: PEP 618 text and headers at the pinned commit |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0618.rst?plain=1#L124-L128 | 2026-11-25 | Part 3: PEP 618 Reference Implementation section linking PR 20921 |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0618.rst?plain=1#L311-L322 | 2026-11-25 | Part 3 stage 8b: PEP 618 'map' section (no separate PEP needed) |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0618.rst?plain=1#L93-L98 | 2026-11-25 | Part 3: PEP 618 credits the ideas post for the idea and name |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0619.rst?plain=1#L22-L24 | 2026-11-25 | Part 3 stage 7: 3.10 release manager role |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0619.rst?plain=1#L45 | 2026-11-25 | Part 3 stage 7a: 3.10.0 alpha 1 date |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0619.rst?plain=1#L45-L59 | 2026-11-25 | Part 3 comparison: 3.10 release schedule |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0619.rst?plain=1#L59 | 2026-11-25 | Part 3 stage 7b: 3.10.0 final date |
| https://github.com/python/peps/commit/11b2de41a7eeb64897494a781274099afcee1102 | 2026-11-25 | Part 3 stage 2: commit adding pep-0618.rst with Status: Draft |
| https://github.com/python/peps/commit/17a0d398102fe484231052ccf6d8881e09538cf9 | 2026-11-25 | Part 3 stage 3b: Second Draft commit (Post-History updated) |
| https://github.com/python/peps/commit/4577e0d6b4ac5b11dff04215b2e66ab73831a352 | 2026-11-25 | Part 3 candidate comparison: PEP 616 marked Final in 2022 |
| https://github.com/python/peps/commit/77462fe146bf137268e3255c918c3aa767242f01 | 2026-11-25 | Part 3 stage 5b: Accepted -> Final commit |
| https://github.com/python/peps/commit/7a94c3e3769f5fb6b6242f1852e916684dc0b4ba | 2026-11-25 | Part 3 stage 3d: Third Draft commit |
| https://github.com/python/peps/commit/908d90ab5c2d85f68eae91786b3747623e3da6d4 | 2026-11-25 | Part 3 candidate comparison: PEP 604 marked Final in 2024 |
| https://github.com/python/peps/commit/a169cac7d59498d3b1d8e611756eac973d0bf402 | 2026-11-25 | Part 3 comparison: 2020-10 PEP 1 rename BDFL-Delegate -> PEP-Delegate |
| https://github.com/python/peps/commit/f95ed1c22eb8e22e7224f2a0379b685c40b87dd1 | 2026-11-25 | Part 3 stage 5a: Draft -> Accepted, Resolution and Post-History added |
| https://github.com/python/peps/pull/1389 | 2026-11-25 | Part 3 stage 2: PEP 618 submission PR (sponsor thanked; 'shouldn't normally require a PEP') |
| https://github.com/python/peps/pull/1399 | 2026-11-25 | Part 3 stage 3b: Second Draft PR, merged by the later delegate |
| https://github.com/python/peps/pull/1429 | 2026-11-25 | Part 3 stage 3d: Third Draft PR adding BDFL-Delegate; mentions the feature freeze |
| https://github.com/python/peps/pull/1435 | 2026-11-25 | Part 3 stage 5a: 'PEP 618: Accepted!' PR |
| https://github.com/python/peps/pull/1458 | 2026-11-25 | Part 3 stage 5b: 'PEP 618: Final' PR |
| https://mail.python.org/archives/list/python-dev@python.org/message/6HTDN4L5PFMOYMUXLTZCGGJYDYMHJGHC/ | 2026-11-25 | Part 3 stage 3b: second-draft announcement on python-dev (Post-History 10-May-2020) |
| https://mail.python.org/archives/list/python-dev@python.org/message/NLWB7FVJGMBBMCF4P3ZKUIE53JPDOWJ3/ | 2026-11-25 | Part 3 stage 4: acceptance of PEP 618 by the PEP-Delegate (Resolution header target); states SC approval of the delegate |
| https://mail.python.org/archives/list/python-ideas@python.org/message/6GFUADSQ5JTF7W7OGWF7XF2NH2XUTUQM/ | 2026-11-25 | Part 3 stage 1: first public proposal of zip(strict=True) on python-ideas (2020-04-20) |
| https://mail.python.org/archives/list/python-ideas@python.org/message/ZBB5L2I45PNLTRW7CCV4FDJO5DB7M5UT/ | 2026-11-25 | Part 3 stage 3a: first-draft announcement on python-ideas (Post-History 01-May-2020) |
| https://mail.python.org/archives/list/python-ideas@python.org/thread/6GFUADSQ5JTF7W7OGWF7XF2NH2XUTUQM/ | 2026-11-25 | Part 3 stage 1: thread view of the original idea discussion |
| https://mail.python.org/archives/list/python-ideas@python.org/thread/ZBB5L2I45PNLTRW7CCV4FDJO5DB7M5UT/ | 2026-11-25 | Part 3 stage 3a: thread of the first discussion round |
| https://www.python.org/downloads/release/python-3100/ | 2026-11-25 | Part 3 stage 7b: Python 3.10.0 release page listing PEP 618 |
| https://github.com/python/peps/tree/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58 | 2026-11-25 | Report header and Part 1: browsable tree of the pinned snapshot |
| https://github.com/python/peps/blob/307dda38d4e7a5760dd4979ae9978a4eb1e70589/pep-0001.txt | 2026-11-25 | Part 1.4: PEP 1 just before the BDFL stepped down (BDFL as final authority) |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0008.rst | 2026-11-25 | Part 2.6 spot-check: Active since its first commit |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0201.rst | 2026-11-25 | Part 2.6 spot-check: 2000-era Final PEP |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0204.rst | 2026-11-25 | Part 2.6 spot-check: 2000-era Rejected PEP |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0458.rst | 2026-11-25 | Part 2.6 spot-check: Accepted, not Final, Deferred in between |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0484.rst | 2026-11-25 | Part 2.6 spot-check: Accepted -> Provisional -> Final, decided by a delegate |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0501.rst | 2026-11-25 | Part 2.6 spot-check: Withdrawn after years Deferred |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0622.rst | 2026-11-25 | Part 2.6 spot-check: Superseded, many authors |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0734.rst | 2026-11-25 | Part 2.6 spot-check: Final via a Steering Council deferral; Resolution date vs commit |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0820.rst | 2026-11-25 | Part 2.6 spot-check: Resolution date earlier than Created (source typo) |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0838.rst | 2026-11-25 | Part 2.6 spot-check: recent Draft with a Sponsor |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-3120.rst | 2026-11-25 | Part 2.6 spot-check: PEP renumbered from pep-3142.txt |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-3136.rst | 2026-11-25 | Part 2.6 spot-check: rejected by the BDFL |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-3150.rst | 2026-11-25 | Part 2.6 spot-check: Deferred, status changed back and forth |
| https://github.com/python/peps/commit/03c79fc1fb908cefa9b2147190a8da127c7250c1 | 2026-11-25 | Part 2.6/2.7: PEP 245 rejection committed late ("Somehow this rejection wasn't checked in") |
| https://github.com/python/peps/commit/0c3b3b07e95049740d4e1990ed6e4f3148d8bb31 | 2026-11-25 | Part 2.6: today's PEP 404 text first committed (as pep-0405.txt, already Final) |
| https://github.com/python/peps/commit/1a638d1d201afdec8af86d8cab034c641e079cb4 | 2026-11-25 | Part 2.6: PEP 250 Draft -> Final (old preamble without a colon) |
| https://github.com/python/peps/commit/5612dc3c3df92a631fe1ecc94a569df5f4353fe9 | 2026-11-25 | Part 2.6: "Accept PEP 418" (parallel Mercurial branches) |
| https://github.com/python/peps/commit/5bdec964dafe1f7d63f17822171eace92190d60f | 2026-11-25 | Part 2.6: Active -> Final housekeeping relabel (PEP 8100 and others) |
| https://github.com/python/peps/commit/8846efd623531c0c50ff417800235ce92dc1d51c | 2026-11-25 | Part 2.6 and 4.4: PEP 572 acceptance commit, the day before the BDFL resigned |
| https://github.com/python/peps/commit/9fab3b64b4f4cf0c03e1a4a73d89010173b7db51 | 2026-11-25 | Part 2.6: "Accept and finalize PEP 357" (old Last Modified header) |
| https://github.com/python/peps/commit/ea8b327a2f824b8769638852d6b3c9016bf02ec4 | 2026-11-25 | Part 2.6: PEP 1 Draft -> Active |
| https://github.com/python/peps/commit/f15f43943fa8318e95cece58005d3fd032855323 | 2026-11-25 | Part 2.6 and cleaning rule history_file_swaps: "swap PEPs 404 and 405" |
| https://github.com/python/peps/commit/8901a86138968325aa428ebdb164af2b16e51837 | 2026-11-25 | Part 2.6 spot-check: "Initial crop of governance model PEPs" (2018-08-25), the commit that added today's PEP 13 file as Active |
| https://github.com/ceciliagalvaoo/python-pep-analysis.git | 2026-11-25 | This repository; clone URL used in the README run instructions |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/pep_sphinx_extensions/pep_processor/transforms/pep_headers.py#L25-L35 | 2026-11-25 | `pep_sphinx_extensions/pep_processor/transforms/pep_headers.py` at the pinned commit, lines 25-35: status/header handling of the PEP renderer cited in Part 1 |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/pep_sphinx_extensions/pep_zero_generator/constants.py#L25-L28 | 2026-11-25 | `pep_sphinx_extensions/pep_zero_generator/constants.py` at the pinned commit, lines 25-28: status/header handling of the PEP renderer cited in Part 1 |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/pep_sphinx_extensions/pep_zero_generator/constants.py#L3-L24 | 2026-11-25 | `pep_sphinx_extensions/pep_zero_generator/constants.py` at the pinned commit, lines 3-24: status/header handling of the PEP renderer cited in Part 1 |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/pep_sphinx_extensions/pep_zero_generator/constants.py#L34-L41 | 2026-11-25 | `pep_sphinx_extensions/pep_zero_generator/constants.py` at the pinned commit, lines 34-41: status/header handling of the PEP renderer cited in Part 1 |
| https://github.com/python/peps/commit/0d119b656d7d7d80a1b88ebdb92006964b8e35c4 | 2026-11-25 | python/peps commit of 2019-09-18 ("PEP 1: Update language on sponsorships (#1170)"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/12ff0d6e7289ef7a79cfd0426a23d0c57fc45862 | 2026-11-25 | python/peps commit of 2010-03-05 ("Clarify the current practices of how to develop a PEP."); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/30784d40447b1879a7ab099454a2d1854e1a8e70 | 2026-11-25 | python/peps commit of 2016-06-25 ("Update PEP VCS References. Point to the github repository."); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/307dda38d4e7a5760dd4979ae9978a4eb1e70589 | 2026-11-25 | python/peps commit of 2018-07-08 ("PEP 1: Add a separate "Provisional" PEP status (#577)"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/33edbc721253872374fa76a06e9a0ffa1ad79f54 | 2026-11-25 | python/peps commit of 2001-03-21 ("Status: can now also be "Replaced" (thanks AMK)."); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/3fc3e11bc21e6c7c3567a60c23edb5be95ba5af3 | 2026-11-25 | python/peps commit of 2016-06-03 ("Add a .gitignore in preparation for moving to GitHub"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/41021a4bf9c3d410c7082cb514d8805e1eea2c8d | 2026-11-25 | python/peps commit of 2000-07-13 ("Initial set of Python Enhancement Proposals"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/42303d9a9a156fb67c71bda445039f93fa9de354 | 2026-11-25 | python/peps commit of 2011-10-06 ("Fix broken links in pep-0001.txt. Update the information with pointers to hg and devguide."); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/445a9e61db6b50620ffc1bbe68f6fe31d267ddf2 | 2026-11-25 | python/peps commit of 2026-10-26 ("PEP 1: List the PPC as authorized PEP sponsors along with anyone they appoint (#5196)"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/56904fc1425071f283d7d2c54e7400935156e44a | 2026-11-25 | python/peps commit of 2021-10-18 ("PEP 1: PEP editors are pre-approved as sponsors (#2112)"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/593dc15c116cc4c2c3f06c77e15ac12de307cab1 | 2026-11-25 | python/peps commit of 2020-07-29 ("PEP 1: Remove mentions of peps@python.org, update the process (#1541)"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/73310d446896704e8a434fcd704463fd47b0364b | 2026-11-25 | python/peps commit of 2012-05-06 ("Add the BDFL-Delegate field, using myself as the test case."); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/74357670281d69896b5e947501607d19eb1b5129 | 2026-11-25 | python/peps commit of 2005-08-13 ("added new Process PEP type"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/7518444718f321b9f3a74b275788e2c2d362235e | 2026-11-25 | python/peps commit of 2022-03-09 ("PEP 1 & 12: Link Post-History dates to discussion threads (#2358)"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/7ce8ba5d99b0924eea792e26cb80025bc973c0a6 | 2026-11-25 | python/peps commit of 2001-03-21 ("Some updates based on feedback from PEP authors.  Also, this applies SF patch #410223 by Andrew Kuchling, describing the new Replaces: and Replaced-by: headers."); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/8122474fe846dcfd22c14bd98e3c965c9eb04cc9 | 2026-11-25 | python/peps commit of 2013-04-07 ("PEP process changes triggered by the packaging PEPs"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/84fc526aaad90cc3cc4c877b217b0ed9dd53e212 | 2026-11-25 | python/peps commit of 2023-11-29 ("PEP 1: Mention the Typing Council (#3550)"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/86fcb76ff6763002f89de3309de9de83cac21ba7 | 2026-11-25 | python/peps commit of 2000-07-25 ("Fleshed out the bulk of the guidelines, after internal discussion among the PEP authors and the BDFL."); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/88131a0fe2cc55af221499b2f2fb14591d79b53a | 2026-11-25 | python/peps commit of 2016-06-15 ("The peps repo has migrated!"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/d226c15c820ded52c7c7fb2f9186bc13ebb9d528 | 2026-11-25 | python/peps commit of 2023-09-21 ("PEP 1: Stop recommending Typing-SIG (it has ceased to be!) (#3453)"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/e78fb6623091f913fecae2e71675ada6da1035cb | 2026-11-25 | python/peps commit of 2005-08-13 ("Process PEPs may also be Active"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/f6abb96c8a9fdbb4eceefd2c86fe36752d72edc0 | 2026-11-25 | python/peps commit of 2018-10-27 ("Remove Guido from list of PEP editors and add note about future governance (#813)"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://github.com/python/peps/commit/fcbc01ee4544d614ffa4f9ab80b54a7e169ca842 | 2026-11-25 | python/peps commit of 2012-05-05 ("Update PEP 1 to better reflect current practice"); dated evidence for the process-change timeline (ancestor of the pinned commit) |
| https://astral.sh/uv/0.13.10/install.sh | 2026-11-26 | Standalone installer for uv 0.13.10 (non-root), named in the README toolchain section |

## Line-anchored citations

Each row is a line-anchored permalink (to the pinned commit) quoted in the report or the
process-change timeline. The whole-file permalink of each of these files is also listed above.

| URL | Accessed | Used for |
|---|---|---|
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L106-L117 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 106-117: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L11-L24 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 11-24: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L114-L117 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 114-117: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L120-L130 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 120-130: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L128-L130 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 128-130: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L132-L139 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 132-139: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L135-L139 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 135-139: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L135-L157 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 135-157: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L172-L174 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 172-174: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L176-L180 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 176-180: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L186-L190 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 186-190: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L192-L210 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 192-210: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L201-L203 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 201-203: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L205-L208 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 205-208: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L212-L233 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 212-233: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L212-L245 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 212-245: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L22-L24 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 22-24: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L237-L239 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 237-239: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L241-L245 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 241-245: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L247-L255 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 247-255: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L263-L267 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 263-267: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L270-L309 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 270-309: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L279 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, line 279: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L279-L297 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 279-297: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L279-L328 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 279-328: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L311-L318 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 311-318: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L320-L328 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 320-328: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L33-L43 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 33-43: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L331-L414 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 331-414: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L334-L339 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 334-339: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L337-L339 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 337-339: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L341-L344 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 341-344: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L346-L394 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 346-394: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L352-L355 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 352-355: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L365-L368 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 365-368: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L365-L394 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 365-394: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L369-L371 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 369-371: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L383-L387 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 383-387: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L392-L394 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 392-394: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L396-L400 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 396-400: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L402-L410 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 402-410: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L420-L433 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 420-433: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L435-L438 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 435-438: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L440-L442 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 440-442: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L440-L444 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 440-444: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L442-L444 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 442-444: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L451-L453 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 451-453: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L455-L459 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 455-459: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L46-L73 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 46-73: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L461-L468 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 461-468: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L470-L471 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 470-471: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L474-L482 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 474-482: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L477-L482 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 477-482: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L489-L492 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 489-492: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L494-L495 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 494-495: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L511-L517 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 511-517: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L511-L552 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 511-552: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L519-L523 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 519-523: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L534-L539 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 534-539: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L545-L552 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 545-552: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L554-L564 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 554-564: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L635-L636 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 635-636: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L638 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, line 638: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L64-L73 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 64-73: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L671-L674 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 671-674: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L676-L678 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 676-678: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L680-L683 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 680-683: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L693-L695 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 693-695: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L714-L718 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 714-718: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L737-L739 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 737-739: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L737-L748 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 737-748: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L751-L772 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 751-772: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L766-L772 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 766-772: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L775-L845 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 775-845: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L786-L790 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 786-790: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L79-L85 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 79-85: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L808-L811 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 808-811: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L844-L845 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 844-845: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L88-L92 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 88-92: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L95-L103 | 2026-11-25 | `peps/pep-0001.rst` at the pinned commit, lines 95-103: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L1-L7 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 1-7: passage quoted or cited in the process-change timeline |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L107-L108 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 107-108: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L127-L132 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 127-132: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L149-L166 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 149-166: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L186-L206 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 186-206: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L186-L311 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 186-311: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L212-L230 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 212-230: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L220-L222 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 220-222: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L233-L237 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 233-237: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L240-L300 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 240-300: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L291-L293 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 291-293: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L303-L311 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 303-311: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L317-L323 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 317-323: passage quoted or cited in the process-change timeline and report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L317-L337 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 317-337: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L340-L351 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 340-351: passage quoted or cited in the process-change timeline and report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L354-L364 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 354-364: passage quoted or cited in the process-change timeline |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L43-L46 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 43-46: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L67-L95 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 67-95: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L98-L124 | 2026-11-25 | `peps/pep-0013.rst` at the pinned commit, lines 98-124: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0101.rst?plain=1#L13-L32 | 2026-11-25 | `peps/pep-0101.rst` at the pinned commit, lines 13-32: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0387.rst?plain=1#L145-L156 | 2026-11-25 | `peps/pep-0387.rst` at the pinned commit, lines 145-156: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0387.rst?plain=1#L21-L35 | 2026-11-25 | `peps/pep-0387.rst` at the pinned commit, lines 21-35: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0453.rst?plain=1#L299-L301 | 2026-11-25 | `peps/pep-0453.rst` at the pinned commit, lines 299-301: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0512.rst?plain=1#L117-L127 | 2026-11-25 | `peps/pep-0512.rst` at the pinned commit, lines 117-127: passage quoted or cited in the process-change timeline |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0609.rst?plain=1#L164-L177 | 2026-11-25 | `peps/pep-0609.rst` at the pinned commit, lines 164-177: passage quoted or cited in the process-change timeline and report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0729.rst?plain=1#L1-L11 | 2026-11-25 | `peps/pep-0729.rst` at the pinned commit, lines 1-11: passage quoted or cited in the process-change timeline |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0729.rst?plain=1#L113-L119 | 2026-11-25 | `peps/pep-0729.rst` at the pinned commit, lines 113-119: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0729.rst?plain=1#L156-L224 | 2026-11-25 | `peps/pep-0729.rst` at the pinned commit, lines 156-224: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0729.rst?plain=1#L213-L224 | 2026-11-25 | `peps/pep-0729.rst` at the pinned commit, lines 213-224: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0729.rst?plain=1#L253-L256 | 2026-11-25 | `peps/pep-0729.rst` at the pinned commit, lines 253-256: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst?plain=1#L1-L17 | 2026-11-25 | `peps/pep-0772.rst` at the pinned commit, lines 1-17: passage quoted or cited in the process-change timeline and report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst?plain=1#L110-L117 | 2026-11-25 | `peps/pep-0772.rst` at the pinned commit, lines 110-117: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst?plain=1#L135-L231 | 2026-11-25 | `peps/pep-0772.rst` at the pinned commit, lines 135-231: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst?plain=1#L155-L193 | 2026-11-25 | `peps/pep-0772.rst` at the pinned commit, lines 155-193: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst?plain=1#L178-L193 | 2026-11-25 | `peps/pep-0772.rst` at the pinned commit, lines 178-193: passage quoted or cited in the process-change timeline |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst?plain=1#L203-L212 | 2026-11-25 | `peps/pep-0772.rst` at the pinned commit, lines 203-212: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-8001.rst?plain=1#L83-L85 | 2026-11-25 | `peps/pep-8001.rst` at the pinned commit, lines 83-85: passage quoted or cited in the report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-8001.rst?plain=1#L83-L98 | 2026-11-25 | `peps/pep-8001.rst` at the pinned commit, lines 83-98: passage quoted or cited in the process-change timeline |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-8016.rst?plain=1#L31-L35 | 2026-11-25 | `peps/pep-8016.rst` at the pinned commit, lines 31-35: passage quoted or cited in the process-change timeline and report |
| https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-8100.rst?plain=1#L35-L39 | 2026-11-25 | `peps/pep-8100.rst` at the pinned commit, lines 35-39: passage quoted or cited in the process-change timeline and report |
