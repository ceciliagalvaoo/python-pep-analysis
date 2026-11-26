"""Normalisation of header values: statuses, dates and people (authors, sponsors, delegates)."""

from __future__ import annotations

import datetime as dt
import re
import unicodedata
from dataclasses import dataclass

from pep_analysis import config

# --------------------------------------------------------------------------- statuses

_CANONICAL_BY_KEY = {s.casefold(): s for s in config.CANONICAL_STATUSES}

# Spelling errors found in the history (not synonyms): mapped explicitly so the rule is
# transparent and deterministic rather than fuzzy-matched.
STATUS_TYPOS: dict[str, str] = {
    "acepted": "Accepted",
    "withdrawal": "Withdrawn",
    "finished": "Final",
}


@dataclass(frozen=True)
class StatusResult:
    """Outcome of normalising one raw Status value."""

    status: str | None  # canonical status, or None if missing/unknown
    rule: str  # exact | case_or_space | synonym | typo | missing | unknown


def normalise_status(raw: str | None) -> StatusResult:
    """Map a raw Status header value to a canonical PEP 1 status.

    Rules, in order: exact match; match after collapsing whitespace and case folding;
    known historic synonym (config.STATUS_SYNONYMS); known typo (STATUS_TYPOS).
    Anything else is reported as unknown and not guessed.
    """
    if raw is None or not raw.strip():
        return StatusResult(None, "missing")
    if raw in config.CANONICAL_STATUSES:
        return StatusResult(raw, "exact")
    key = " ".join(raw.split()).casefold()
    if key in _CANONICAL_BY_KEY:
        return StatusResult(_CANONICAL_BY_KEY[key], "case_or_space")
    if key in config.STATUS_SYNONYMS:
        return StatusResult(config.STATUS_SYNONYMS[key], "synonym")
    if key in STATUS_TYPOS:
        return StatusResult(STATUS_TYPOS[key], "typo")
    return StatusResult(None, "unknown")


# --------------------------------------------------------------------------- dates

# (format name, regex, strptime pattern). The regex extracts the date part so that
# decorations around it (rst links, comments) do not prevent parsing.
_DATE_FORMATS: tuple[tuple[str, re.Pattern[str], str], ...] = (
    ("DD-Mon-YYYY", re.compile(r"\b(\d{1,2}-[A-Za-z]{3}-\d{4})\b"), "%d-%b-%Y"),
    ("DD-Month-YYYY", re.compile(r"\b(\d{1,2}-[A-Za-z]{4,9}-\d{4})\b"), "%d-%B-%Y"),
    ("YYYY-MM-DD", re.compile(r"\b(\d{4}-\d{2}-\d{2})\b"), "%Y-%m-%d"),
    ("DD Mon YYYY", re.compile(r"\b(\d{1,2} [A-Za-z]{3} \d{4})\b"), "%d %b %Y"),
    ("DD Month YYYY", re.compile(r"\b(\d{1,2} [A-Za-z]{4,9} \d{4})\b"), "%d %B %Y"),
)

_MONTH_NAMES = (
    "january",
    "february",
    "march",
    "april",
    "may",
    "june",
    "july",
    "august",
    "september",
    "october",
    "november",
    "december",
)
# Full names and three-letter abbreviations ("sep" and "sept" both accepted).
_MONTHS: dict[str, int] = {
    **{name: i for i, name in enumerate(_MONTH_NAMES, 1)},
    **{name[:3]: i for i, name in enumerate(_MONTH_NAMES, 1)},
    "sept": 9,
}


def _manual_parse(text: str, pattern: str) -> dt.date | None:
    """Locale-independent date parsing for the patterns above (no strptime/locale)."""
    parts = re.split(r"[- ]", text)
    try:
        if pattern == "%Y-%m-%d":
            return dt.date(int(parts[0]), int(parts[1]), int(parts[2]))
        day, month, year = parts
        month_no = _MONTHS.get(month.casefold())
        if month_no is None:
            return None
        return dt.date(int(year), month_no, int(day))
    except ValueError:
        return None


def parse_date(raw: str | None) -> tuple[dt.date | None, str]:
    """Parse the first date in `raw`; return (date, format name) or (None, reason)."""
    if raw is None or not raw.strip():
        return None, "missing"
    for name, regex, pattern in _DATE_FORMATS:
        match = regex.search(raw)
        if match:
            parsed = _manual_parse(match.group(1), pattern)
            if parsed is not None:
                return parsed, name
    return None, "unparseable"


def parse_all_dates(raw: str | None) -> list[dt.date]:
    """All DD-Mon-YYYY dates in a value (used for Post-History), in order of appearance."""
    if not raw:
        return []
    found = []
    for match in _DATE_FORMATS[0][1].finditer(raw):
        parsed = _manual_parse(match.group(1), "%d-%b-%Y")
        if parsed is not None:
            found.append(parsed)
    return found


# --------------------------------------------------------------------------- people


@dataclass(frozen=True)
class Person:
    """One person named in an Author/Sponsor/Delegate header."""

    name: str  # display name after normalisation (emails never kept here)
    key: str  # comparison key: accent-free, case-folded, whitespace-collapsed
    email: str | None  # lower-cased address, used only to merge aliases; never published
    form: str  # name_email | name_obfuscated_email | email_name | name_only | email_only


_EMAIL = r"[^\s<>()@,]+@[^\s<>(),]+"
# Anything inside <...> is treated as an address, including obfuscated forms such as
# "<jane at example. com>" used by some PEPs to avoid spam harvesting.
_NAME_EMAIL = re.compile(r"^(?P<name>[^<>]*?)\s*<(?P<email>[^<>]+)>$")
_EMAIL_NAME = re.compile(rf"^(?P<email>{_EMAIL})\s*\((?P<name>[^()]*)\)$")
_EMAIL_ONLY = re.compile(rf"^<?(?P<email>{_EMAIL})>?$")


def clean_email(raw: str) -> str:
    """Lower-case an address and undo ' at ' / ' dot ' obfuscation (for alias matching only)."""
    email = raw.strip().lower()
    email = re.sub(r"\s+at\s+", "@", email)
    email = re.sub(r"\s+dot\s+", ".", email)
    return re.sub(r"\s+", "", email)


# "et al" and similar trailers that do not name a person.
_ET_AL = re.compile(r"^(et\.? al\.?|and others|others)$", re.IGNORECASE)


def name_key(name: str) -> str:
    """Comparison key for a name: NFKD, accents removed, case-folded, single spaces.

    Also unifies punctuation variants such as "A.M. Kuchling" / "A. M. Kuchling".
    """
    decomposed = unicodedata.normalize("NFKD", name)
    no_accents = "".join(c for c in decomposed if not unicodedata.combining(c))
    spaced = re.sub(r"\.\s*", ". ", no_accents)
    return " ".join(spaced.replace('"', "").split()).casefold().strip()


def split_people(value: str | None) -> tuple[list[str], dict[str, int]]:
    """Split a people header into individual entries.

    Separators: commas outside <...> and (...), semicolons, and the word "and" between two
    entries. Returns the parts and counters of which separators/trailers were seen.
    """
    stats: dict[str, int] = {}
    if value is None or not value.strip():
        return [], stats
    parts: list[str] = []
    depth = 0
    buf: list[str] = []
    for char in value:
        if char in "<(":
            depth += 1
        elif char in ">)":
            depth = max(0, depth - 1)
        if depth == 0 and char in ",;":
            stats["sep_comma" if char == "," else "sep_semicolon"] = (
                stats.get("sep_comma" if char == "," else "sep_semicolon", 0) + 1
            )
            parts.append("".join(buf))
            buf = []
            continue
        buf.append(char)
    parts.append("".join(buf))
    out: list[str] = []
    for part in parts:
        cleaned = " ".join(part.split())
        if not cleaned:
            stats["empty_part"] = stats.get("empty_part", 0) + 1
            continue
        # "A <a@x> and B <b@y>": split on " and " only when both sides look like entries
        # with an email, so names such as "Python core team and community" stay whole.
        pieces = re.split(r"\s+and\s+(?=[^<>]*<)", cleaned) if cleaned.count("@") > 1 else [cleaned]
        if len(pieces) > 1:
            stats["sep_and"] = stats.get("sep_and", 0) + len(pieces) - 1
        for piece in pieces:
            if _ET_AL.match(piece.strip()):
                stats["et_al"] = stats.get("et_al", 0) + 1
                continue
            out.append(piece.strip())
    return out, stats


def parse_person(entry: str) -> Person:
    """Parse one entry ("Name <email>", "email (Name)", "Name" or "email")."""
    entry = unicodedata.normalize("NFC", entry.strip())
    for regex, form in ((_NAME_EMAIL, "name_email"), (_EMAIL_NAME, "email_name")):
        match = regex.match(entry)
        if match and match.group("name").strip():
            name = " ".join(match.group("name").split()).strip("\"' ")
            obfuscated = "@" not in match.group("email")
            return Person(
                name,
                name_key(name),
                clean_email(match.group("email")),
                "name_obfuscated_email" if obfuscated else form,
            )
    match = _EMAIL_ONLY.match(entry)
    if match:
        email = match.group("email").lower()
        # No name given: use the local part as a stand-in key; aliases may merge it later.
        return Person(email.split("@", 1)[0], name_key(email.split("@", 1)[0]), email, "email_only")
    name = " ".join(entry.split()).strip("\"' ")
    return Person(name, name_key(name), None, "name_only")


def is_group_author(person: Person) -> bool:
    """Return True for entries naming a group ("The Python core team and community")."""
    return any(re.search(p, person.key) for p in config.GROUP_AUTHOR_PATTERNS)


class AliasResolver:
    """Union-find over people: entries sharing a name key or an email are the same person.

    This merges, e.g., the same name written with and without accents, or two spellings of
    a name used with the same address. Merges are recorded for the cleaning log.
    """

    def __init__(self) -> None:
        """Create an empty resolver."""
        self._parent: dict[str, str] = {}

    def _find(self, item: str) -> str:
        self._parent.setdefault(item, item)
        while self._parent[item] != item:
            self._parent[item] = self._parent[self._parent[item]]
            item = self._parent[item]
        return item

    def _union(self, a: str, b: str) -> None:
        ra, rb = self._find(a), self._find(b)
        if ra != rb:
            # Deterministic representative: the smallest name node (emails never represent).
            lo, hi = sorted((ra, rb), key=lambda n: (not n.startswith("n:"), n))
            self._parent[hi] = lo

    def add(self, person: Person) -> None:
        """Register a person entry."""
        self._find("n:" + person.key)
        if person.email:
            self._union("n:" + person.key, "e:" + person.email)

    def canonical(self, person: Person) -> str:
        """Return the identifier of the merged person (stable across runs)."""
        return self._find("n:" + person.key)

    def groups(self) -> dict[str, list[str]]:
        """Map canonical id -> sorted name keys merged into it (only names, no emails)."""
        out: dict[str, list[str]] = {}
        for node in sorted(self._parent):
            if node.startswith("n:"):
                out.setdefault(self._find(node), []).append(node[2:])
        return out
