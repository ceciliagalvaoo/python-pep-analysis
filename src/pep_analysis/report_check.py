"""Check that every number quoted in docs/report.md comes from the pipeline output.

Convention used in the report (plain Markdown, the comments are invisible when rendered):

* Inline numbers are immediately followed by an HTML comment naming a key of
  output/numbers.json: ``131<!-- n:outcomes.count.Rejected -->`` or
  ``34.6%<!-- n:outcomes.all.no_pct -->``. Commas, a trailing ``%``, Markdown emphasis
  and backticks around the value are ignored when comparing.
* Whole tables are copied between ``<!-- table:NAME -->`` and ``<!-- /table -->`` and
  must be identical to output/tables/NAME.md. ``verify-report --fix`` rewrites these
  blocks from the output (inline numbers are never rewritten automatically).
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pathlib import Path

_INLINE = re.compile(r"(?P<val>[^\s(\[]+?)[*_`]*\s?<!--\s*n:(?P<key>[\w.\-/]+)\s*-->")
_TABLE = re.compile(
    r"(?P<open><!--\s*table:(?P<name>[\w\-]+)\s*-->\n)(?P<body>.*?)(?P<close><!--\s*/table\s*-->)",
    re.DOTALL,
)


@dataclass
class CheckResult:
    """Outcome of a report check."""

    checked_numbers: int = 0
    checked_tables: int = 0
    errors: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        """True when nothing failed."""
        return not self.errors


def _canon(token: str) -> str:
    """Normalise a quoted value for comparison: drop emphasis, commas, % and backticks."""
    token = token.strip("*_`").removesuffix("%").replace(",", "")
    return token.strip("*_`")


def _value_str(value: object) -> str:
    if isinstance(value, float) and value == int(value):
        return str(int(value))
    return str(value)


def check_report(
    report: Path, numbers_path: Path, tables_dir: Path, *, fix: bool = False
) -> CheckResult:
    """Verify (and optionally fix table blocks in) the report."""
    result = CheckResult()
    numbers = json.loads(numbers_path.read_text(encoding="utf-8"))
    text = report.read_text(encoding="utf-8")

    for line_no, line in enumerate(text.splitlines(), 1):
        for match in _INLINE.finditer(line):
            result.checked_numbers += 1
            key, quoted = match.group("key"), _canon(match.group("val"))
            if key not in numbers:
                result.errors.append(f"line {line_no}: unknown key {key!r}")
                continue
            expected = _value_str(numbers[key])
            if quoted != expected:
                result.errors.append(
                    f"line {line_no}: {key} is {expected!r} in numbers.json, "
                    f"{quoted!r} in the report"
                )

    def replace(match: re.Match[str]) -> str:
        result.checked_tables += 1
        name = match.group("name")
        path = tables_dir / f"{name}.md"
        if not path.exists():
            result.errors.append(f"table {name!r}: output/tables/{name}.md does not exist")
            return match.group(0)
        expected = path.read_text(encoding="utf-8")
        if match.group("body") != expected:
            if fix:
                return match.group("open") + expected + match.group("close")
            result.errors.append(f"table {name!r} differs from output/tables/{name}.md")
        return match.group(0)

    new_text = _TABLE.sub(replace, text)
    if fix and new_text != text:
        report.write_text(new_text, encoding="utf-8")
    return result
