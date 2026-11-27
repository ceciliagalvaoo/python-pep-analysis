"""Tests for status, date and people normalisation."""

import datetime as dt

import pytest

from pep_analysis import normalise


@pytest.mark.parametrize(
    ("raw", "status", "rule"),
    [
        ("Final", "Final", "exact"),
        ("  final ", "Final", "case_or_space"),
        ("april fool!", "April Fool!", "case_or_space"),
        ("Replaced", "Superseded", "synonym"),
        ("Incomplete", "Draft", "synonym"),
        ("Acepted", "Accepted", "typo"),
        ("Withdrawal", "Withdrawn", "typo"),
        ("", None, "missing"),
        (None, None, "missing"),
        ("Maybe", None, "unknown"),
    ],
)
def test_normalise_status(raw, status, rule):
    result = normalise.normalise_status(raw)
    assert (result.status, result.rule) == (status, rule)


@pytest.mark.parametrize(
    ("raw", "expected", "fmt"),
    [
        ("13-Jun-2000", dt.date(2000, 6, 13), "DD-Mon-YYYY"),
        ("1-jun-2000", dt.date(2000, 6, 1), "DD-Mon-YYYY"),
        ("13-June-2000", dt.date(2000, 6, 13), "DD-Month-YYYY"),
        ("2000-06-13", dt.date(2000, 6, 13), "YYYY-MM-DD"),
        ("`08-May-2023 <https://discuss.python.org/t/1/2>`__", dt.date(2023, 5, 8), "DD-Mon-YYYY"),
        ("31-Feb-2000", None, "unparseable"),
        ("soon", None, "unparseable"),
        (None, None, "missing"),
    ],
)
def test_parse_date(raw, expected, fmt):
    assert normalise.parse_date(raw) == (expected, fmt)


def test_parse_all_dates_from_post_history():
    raw = "`01-Jan-2020 <https://x/1>`__, 02-Feb-2021,\n 3-Mar-2022"
    assert normalise.parse_all_dates(raw) == [
        dt.date(2020, 1, 1),
        dt.date(2021, 2, 2),
        dt.date(2022, 3, 3),
    ]


def test_split_people_separators_and_trailers():
    parts, seps = normalise.split_people(
        "A Person <a@x.org>, B Person <b, c@x.org>, C Person et al, , et al."
    )
    assert parts == ["A Person <a@x.org>", "B Person <b, c@x.org>", "C Person et al"]
    assert seps["sep_comma"] == 4
    assert seps["empty_part"] == 1
    assert seps["et_al"] == 1


def test_split_people_and_between_email_entries_only():
    parts, _ = normalise.split_people("A One <a@x.org> and B Two <b@x.org>")
    assert parts == ["A One <a@x.org>", "B Two <b@x.org>"]
    parts, _ = normalise.split_people("The Python core team and community")
    assert parts == ["The Python core team and community"]


def test_parse_person_forms():
    p = normalise.parse_person("Jane Doe <Jane@Example.org>")
    assert (p.name, p.email, p.form) == ("Jane Doe", "jane@example.org", "name_email")
    p = normalise.parse_person("jane@example.org (Jane Doe)")
    assert (p.name, p.form) == ("Jane Doe", "email_name")
    p = normalise.parse_person("Jane Doe <jane at example. org>")
    assert (p.email, p.form) == ("jane@example.org", "name_obfuscated_email")
    p = normalise.parse_person("Jane Doe")
    assert (p.email, p.form) == (None, "name_only")


def test_name_key_folds_accents_case_and_initials():
    assert normalise.name_key("Martin v. Löwis") == normalise.name_key("martin V.  Lowis")
    assert normalise.name_key("A.M. Kuchling") == normalise.name_key("A. M. Kuchling")


def test_group_author_detection():
    assert normalise.is_group_author(normalise.parse_person("The Python core team and community"))
    assert not normalise.is_group_author(normalise.parse_person("Jane Doe"))


def test_alias_resolver_merges_by_email_and_key():
    r = normalise.AliasResolver()
    a = normalise.parse_person("Jane Doe <jane@x.org>")
    b = normalise.parse_person("Jane Q. Doe <JANE@x.org>")
    c = normalise.parse_person("Jane Doé")
    d = normalise.parse_person("John Roe")
    for p in (a, b, c, d):
        r.add(p)
    assert r.canonical(a) == r.canonical(b) == r.canonical(c)
    assert r.canonical(d) != r.canonical(a)
    merged = [keys for keys in r.groups().values() if len(keys) > 1]
    assert merged == [["jane doe", "jane q. doe"]]
