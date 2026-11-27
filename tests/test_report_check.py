"""Tests for the report/number consistency check."""

import json

from pep_analysis.report_check import check_report


def _setup(tmp_path, report_text):
    (tmp_path / "tables").mkdir()
    (tmp_path / "tables" / "demo.md").write_text("| a |\n|---|\n| 1 |\n", encoding="utf-8")
    (tmp_path / "numbers.json").write_text(
        json.dumps({"x.count": 131, "x.pct": 34.6, "pin": "abc"}), encoding="utf-8"
    )
    report = tmp_path / "report.md"
    report.write_text(report_text, encoding="utf-8")
    return report


def test_matching_numbers_and_tables_pass(tmp_path):
    report = _setup(
        tmp_path,
        "We saw **131**<!-- n:x.count --> PEPs, 34.6%<!-- n:x.pct -->, pin `abc`<!-- n:pin -->.\n"
        "<!-- table:demo -->\n| a |\n|---|\n| 1 |\n<!-- /table -->\n",
    )
    result = check_report(report, tmp_path / "numbers.json", tmp_path / "tables")
    assert result.ok, result.errors
    assert (result.checked_numbers, result.checked_tables) == (3, 1)


def test_mismatch_unknown_key_and_stale_table_fail(tmp_path):
    report = _setup(
        tmp_path,
        "130<!-- n:x.count --> and 1<!-- n:missing -->\n"
        "<!-- table:demo -->\n| a |\n|---|\n| 2 |\n<!-- /table -->\n",
    )
    result = check_report(report, tmp_path / "numbers.json", tmp_path / "tables")
    assert len(result.errors) == 3


def test_fix_rewrites_table_blocks(tmp_path):
    report = _setup(tmp_path, "<!-- table:demo -->\nold\n<!-- /table -->\n")
    check_report(report, tmp_path / "numbers.json", tmp_path / "tables", fix=True)
    assert "| 1 |" in report.read_text(encoding="utf-8")
    assert check_report(report, tmp_path / "numbers.json", tmp_path / "tables").ok


def test_cli_checks_report_and_readme(tmp_path, monkeypatch, capsys):
    from pep_analysis import cli, config  # noqa: PLC0415 - patched below

    report = _setup(tmp_path, "131<!-- n:x.count -->\n")
    readme = tmp_path / "README.md"
    readme.write_text("Wrong: 999<!-- n:x.count -->\n", encoding="utf-8")
    monkeypatch.setattr(config, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(config, "OUTPUT_DIR", tmp_path)
    monkeypatch.setattr(config, "CHECKED_DOCUMENTS", (report, readme))
    assert cli.main(["verify-report"]) == 1
    out = capsys.readouterr().out
    assert "in report.md: OK" in out
    assert "ERROR README.md:" in out
    readme.write_text("Right: 131<!-- n:x.count -->\n", encoding="utf-8")
    assert cli.main(["verify-report"]) == 0
