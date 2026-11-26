"""Parse the RFC 822 style preamble at the top of a PEP file."""

from __future__ import annotations

import re

# A header line: "Name: value". Names are letters, digits and hyphens (e.g. BDFL-Delegate),
# at most two words ("Last Modified" appears in old revisions).
_HEADER_LINE = re.compile(r"^([A-Za-z][A-Za-z0-9-]*(?: [A-Za-z][A-Za-z0-9-]*)?):(.*)$")


def decode(raw: bytes) -> tuple[str, bool]:
    """Decode file bytes as UTF-8, falling back to Latin-1 for old files.

    Returns the text and whether the fallback was needed (counted in the cleaning log).
    A UTF-8 byte order mark is dropped.
    """
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("latin-1"), True
    return text.removeprefix("﻿"), False


def parse_preamble(text: str, skipped: list[str] | None = None) -> dict[str, str]:
    """Return the header fields of a PEP as a dict (header name -> unfolded value).

    The preamble runs from the first line to the first blank line, and the first line must
    be a header. Continuation lines (starting with whitespace) are joined to the previous
    field with a single space, as in RFC 822 unfolding. Lines inside the preamble that are
    not headers (old revisions contain e.g. "Version $Revision$" without a colon) are
    skipped, not treated as the end of the preamble; they are appended to `skipped` when a
    list is given. Header names may contain one space ("Last Modified: $Date$").
    Header names are kept as written; use `get_field` for a case-insensitive lookup.
    Values are stripped, which also removes column alignment ("Status:      Final").
    Returns an empty dict when the text does not start with a header or has no PEP field.
    """
    fields: dict[str, str] = {}
    current: str | None = None
    skipping = False  # inside a repeated or malformed header whose value is ignored
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    for index, line in enumerate(lines):
        if not line.strip():
            break
        if line[0] in " \t":
            if skipping or current is None:
                continue
            fields[current] = f"{fields[current]} {line.strip()}".strip()
            continue
        match = _HEADER_LINE.match(line)
        if match is None:
            if index == 0:
                return {}  # the file does not start with a preamble
            if skipped is not None:
                skipped.append(line)
            skipping = True
            continue
        name = match.group(1)
        # A repeated header keeps the first value; the duplicate is ignored.
        skipping = name in fields
        if skipping:
            continue
        current = name
        fields[current] = match.group(2).strip()
    if "PEP" not in {k.upper() for k in fields}:
        return {}
    return fields


def get_field(fields: dict[str, str], name: str) -> str | None:
    """Case-insensitive header lookup."""
    lowered = name.lower()
    for key, value in fields.items():
        if key.lower() == lowered:
            return value
    return None
