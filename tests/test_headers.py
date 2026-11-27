"""Tests for the PEP preamble parser."""

from pep_analysis import headers

SAMPLE = (
    "PEP: 8\n"
    "Title: Style Guide for Python Code\n"
    "Author: Jane Doe <jane@example.org>,\n"
    "        John Roe <john@example.org>\n"
    "Status:      Active\n"
    "Type: Process\n"
    "Created: 05-Jul-2001\n"
    "\n"
    "Body: this line is not a header\n"
)


def test_parses_fields_and_stops_at_blank_line():
    fields = headers.parse_preamble(SAMPLE)
    assert fields["PEP"] == "8"
    assert "Body" not in fields
    assert fields["Status"] == "Active"  # alignment padding stripped


def test_unfolds_continuation_lines():
    fields = headers.parse_preamble(SAMPLE)
    assert fields["Author"] == "Jane Doe <jane@example.org>, John Roe <john@example.org>"


def test_crlf_and_case_insensitive_lookup():
    fields = headers.parse_preamble(SAMPLE.replace("\n", "\r\n"))
    assert headers.get_field(fields, "status") == "Active"
    assert headers.get_field(fields, "Resolution") is None


def test_duplicate_header_keeps_first_value_and_skips_its_continuation():
    text = "PEP: 1\nStatus: Draft\nStatus: Final\n  more\nType: Process\n\n"
    fields = headers.parse_preamble(text)
    assert fields["Status"] == "Draft"
    assert fields["Type"] == "Process"


def test_no_preamble_returns_empty():
    assert headers.parse_preamble("Some text\nwithout headers\n") == {}
    assert headers.parse_preamble("Title: no PEP number\n\n") == {}


def test_decode_falls_back_to_latin1_and_drops_bom():
    assert headers.decode("PEP: 1\n".encode("utf-8-sig")) == ("PEP: 1\n", False)
    text, fell_back = headers.decode("Author: Martin v. L\xf6wis".encode("latin-1"))
    assert fell_back
    assert text.endswith("L\xf6wis")


def test_non_header_lines_inside_preamble_are_skipped():
    # Shape of pep-0250.txt in 2001 (commit 723eab04): a "Version" line without a colon.
    text = (
        "PEP: 250\nTitle: Using site-packages on All Platforms\nVersion $Revision$\n"
        "Author: gustav@example.org (Paul Moore)\nStatus: Draft\nType: Standards Track\n\n"
    )
    skipped: list[str] = []
    fields = headers.parse_preamble(text, skipped)
    assert fields["Status"] == "Draft"
    assert skipped == ["Version $Revision$"]


def test_two_word_header_name():
    # Shape of pep-0357.txt in 2006 (commit 9fab3b64): "Last Modified: $Date$".
    text = "PEP: 357\nVersion: $Revision$\nLast Modified: $Date$\nStatus: Final\n\n"
    fields = headers.parse_preamble(text)
    assert fields["Last Modified"] == "$Date$"
    assert fields["Status"] == "Final"
