"""Thin, read-only wrapper around the `git` executable.

Every function here reads the studied repository *at the pinned commit*: files come from
`git show/cat-file` on objects reachable from that commit, history from `git log <commit>`.
The working tree of the clone is never read.
"""

from __future__ import annotations

import os
import re
import subprocess
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from pep_analysis import config

if TYPE_CHECKING:
    from collections.abc import Iterator, Sequence
    from pathlib import Path

_HEX40 = re.compile(r"^[0-9a-f]{40}$")


class GitError(RuntimeError):
    """Raised when a git command fails or the pinned commit is unusable."""


def _git_env() -> dict[str, str]:
    """Environment for git: ignore user/system config so results are machine independent."""
    env = dict(os.environ)
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_CONFIG_GLOBAL"] = os.devnull
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["LC_ALL"] = "C"
    env["TZ"] = "UTC"
    return env


# Options passed with -c on every call. They only apply to that git process (no config file
# is changed): disable the rename limit so the 2023 move of ~700 files is still detected as
# renames, and disable pagers/colour.
_GIT_OPTS: tuple[str, ...] = (
    "-c",
    "diff.renameLimit=0",
    "-c",
    "core.pager=cat",
    "-c",
    "color.ui=never",
    "-c",
    "core.quotePath=false",
)


# Commands that read content or history must name an explicit commit; otherwise they would
# silently use HEAD or the working tree. Enforced at run time by `_check_pinned`.
_NEEDS_COMMIT = frozenset({"log", "show", "ls-tree", "rev-list", "diff", "blame"})
_HEX40_IN_ARG = re.compile(r"^[0-9a-f]{40}(:.*)?$")


def _check_pinned(args: Sequence[str]) -> None:
    """Refuse history/content commands that do not name a full 40-character commit."""
    if args and args[0] in _NEEDS_COMMIT and not any(_HEX40_IN_ARG.match(a) for a in args[1:]):
        raise GitError(f"refusing `git {' '.join(args)}`: no explicit 40-character commit given")


def run_git(args: Sequence[str], repo: Path | None = None, *, check: bool = True) -> bytes:
    """Run `git -C <repo> <args>` and return raw stdout.

    History and content commands must name an explicit commit (see `_check_pinned`).
    """
    _check_pinned(args)
    cmd = ["git"]
    if repo is not None:
        cmd += ["-C", str(repo)]
    cmd += [*_GIT_OPTS, *args]
    proc = subprocess.run(cmd, capture_output=True, env=_git_env(), check=False)
    if check and proc.returncode != 0:
        msg = proc.stderr.decode("utf-8", "replace").strip()
        raise GitError(f"git {' '.join(args)} failed ({proc.returncode}): {msg}")
    return proc.stdout


def commit_exists(repo: Path, commit: str) -> bool:
    """Return True if `commit` is a commit object in `repo`."""
    if not repo.joinpath(".git").exists():
        return False
    out = run_git(["cat-file", "-t", commit], repo, check=False)
    return out.strip() == b"commit"


def fetch(repo: Path | None = None, commit: str = config.PEPS_COMMIT) -> Path:
    """Clone the studied repository if needed and make sure the pinned commit is present.

    Fails loudly (GitError) if the commit cannot be found after cloning/fetching.
    """
    repo = repo or config.PEPS_CLONE_DIR
    if not _HEX40.match(commit):
        raise GitError(f"pinned commit must be a full 40-character hash, got {commit!r}")
    if not repo.joinpath(".git").exists():
        repo.parent.mkdir(parents=True, exist_ok=True)
        # Full clone (no --depth): the analysis needs the complete history.
        run_git(["clone", "--no-checkout", config.PEPS_REMOTE_URL, str(repo)])
    if not commit_exists(repo, commit):
        run_git(["fetch", "--quiet", "origin"], repo)
    if not commit_exists(repo, commit):
        raise GitError(
            f"pinned commit {commit} not found in {repo} after fetching {config.PEPS_REMOTE_URL}"
        )
    # Refuse a shallow clone: history would silently be truncated.
    if run_git(["rev-parse", "--is-shallow-repository"], repo).strip() == b"true":
        raise GitError(f"{repo} is a shallow clone; delete it and run `fetch` again")
    return repo


def require_commit(repo: Path, commit: str = config.PEPS_COMMIT) -> None:
    """Fail loudly if the pinned commit is not available locally."""
    if not commit_exists(repo, commit):
        raise GitError(
            f"pinned commit {commit} not available in {repo}; run `uv run pep-analysis fetch`"
        )


def commit_timestamp(repo: Path, commit: str = config.PEPS_COMMIT) -> int:
    """Committer timestamp (Unix seconds) of `commit`."""
    return int(run_git(["show", "-s", "--format=%ct", commit], repo).strip())


def ls_tree(repo: Path, commit: str = config.PEPS_COMMIT) -> list[tuple[str, str]]:
    """Return sorted (path, blob_sha) of every file in the tree of `commit`."""
    out = run_git(["ls-tree", "-r", "-z", "--full-tree", commit], repo)
    items: list[tuple[str, str]] = []
    for rec in out.split(b"\0"):
        if not rec:
            continue
        meta, path = rec.split(b"\t", 1)
        _mode, kind, sha = meta.split()
        if kind == b"blob":
            items.append((path.decode("utf-8"), sha.decode()))
    return sorted(items)


def show_file(repo: Path, path: str, commit: str = config.PEPS_COMMIT) -> bytes:
    """Content of `path` as of `commit` (never the working tree)."""
    return run_git(["show", f"{commit}:{path}"], repo)


@dataclass(frozen=True)
class FileChange:
    """One entry of `git log --raw`: a file touched by a commit."""

    status: str  # A, M, D, R (T for type change); rename similarity is dropped.
    old_path: str
    new_path: str
    new_blob: str  # all zeros for deletions


@dataclass
class Commit:
    """A commit with the file changes `git log --raw` reports for it."""

    sha: str
    author_ts: int
    committer_ts: int
    # Calendar dates (YYYY-MM-DD) in the time zone recorded with the commit, i.e. the date
    # the committer/author saw on their clock. Used for all reported dates and eras.
    author_date: str
    committer_date: str
    parents: tuple[str, ...]
    changes: list[FileChange] = field(default_factory=list)


_NULL_SHA = "0" * 40


def log_with_changes(repo: Path, commit: str = config.PEPS_COMMIT) -> list[Commit]:
    """Full history reachable from `commit`, newest first, in topological order.

    Topological order (children before parents) is what rename tracking needs. It is not
    chronological for parallel branches, so callers sort a file's versions by committer
    timestamp before reading a status sequence from them.

    Uses `--raw -M` so renames are reported (the .txt -> .rst conversion and the 2023 move
    into peps/). Merge commits show no diff by default; their side-branch commits are listed
    individually, which is what a per-file history needs.
    """
    out = run_git(
        [
            "log",
            commit,
            "--topo-order",
            "--raw",
            "-z",
            "-M",
            "--no-abbrev",
            "--format=%x01%H %at %ct %aI %cI %P",
        ],
        repo,
    )
    commits: list[Commit] = []
    for chunk in out.split(b"\x01"):
        if not chunk.strip(b"\0\n"):
            continue
        header, _, rest = chunk.partition(b"\n")
        parts = header.decode().split()
        cur = Commit(
            parts[0],
            int(parts[1]),
            int(parts[2]),
            parts[3][:10],
            parts[4][:10],
            tuple(parts[5:]),
        )
        commits.append(cur)
        cur.changes.extend(_parse_raw_z(rest))
    return commits


def _parse_raw_z(data: bytes) -> Iterator[FileChange]:
    """Parse the NUL-separated output of `git log --raw -z`."""
    fields = data.strip(b"\n").split(b"\0")
    i = 0
    while i < len(fields):
        meta = fields[i].strip(b"\n")
        if not meta.startswith(b":"):
            i += 1
            continue
        parts = meta[1:].decode().split()
        new_blob, status = parts[3], parts[4][0]
        if status in {"R", "C"}:
            old, new = fields[i + 1].decode(), fields[i + 2].decode()
            i += 3
        else:
            old = new = fields[i + 1].decode()
            i += 2
        yield FileChange(status, old, new, new_blob)


class BlobReader:
    """Read many blobs through one `git cat-file --batch` process (fast and read-only)."""

    def __init__(self, repo: Path) -> None:
        """Start the batch process."""
        self._proc = subprocess.Popen(
            ["git", "-C", str(repo), *_GIT_OPTS, "cat-file", "--batch"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            env=_git_env(),
        )

    def read(self, sha: str) -> bytes:
        """Return the content of blob `sha`."""
        if sha == _NULL_SHA:
            return b""
        assert self._proc.stdin is not None  # noqa: S101 - set by Popen(stdin=PIPE)
        assert self._proc.stdout is not None  # noqa: S101 - set by Popen(stdout=PIPE)
        self._proc.stdin.write(sha.encode() + b"\n")
        self._proc.stdin.flush()
        header = self._proc.stdout.readline().split()
        if len(header) < 3 or header[1] != b"blob":
            raise GitError(f"cannot read blob {sha}: {header!r}")
        size = int(header[2])
        data = self._proc.stdout.read(size)
        self._proc.stdout.read(1)  # trailing newline
        return data

    def close(self) -> None:
        """Terminate the batch process."""
        if self._proc.stdin:
            self._proc.stdin.close()
        self._proc.wait()

    def __enter__(self) -> BlobReader:
        """Context manager entry."""
        return self

    def __exit__(self, *exc: object) -> None:
        """Context manager exit."""
        self.close()
