"""Command-line entry point: `uv run pep-analysis <command>`."""

from __future__ import annotations

import argparse
import sys
import time

from pep_analysis import config, gitio


def _fetch(_: argparse.Namespace) -> int:
    repo = gitio.fetch()
    print(f"{repo.relative_to(config.REPO_ROOT)}: pinned commit {config.PEPS_COMMIT} verified")
    return 0


def _extract(_: argparse.Namespace) -> int:
    from pep_analysis import extract  # noqa: PLC0415 - keep CLI start-up light

    records = extract.extract(config.PEPS_CLONE_DIR, config.OUTPUT_DIR / "intermediate")
    print(f"extracted {len(records)} PEPs at {config.PEPS_COMMIT}")
    return 0


def _analyse(_: argparse.Namespace) -> int:
    from pep_analysis import analyse  # noqa: PLC0415

    numbers = analyse.analyse(config.OUTPUT_DIR / "intermediate", config.OUTPUT_DIR)
    print(f"wrote {len(numbers)} numbers to output/numbers.json and tables to output/tables/")
    return 0


def _charts(_: argparse.Namespace) -> int:
    from pep_analysis import charts  # noqa: PLC0415

    made = charts.make_charts(config.OUTPUT_DIR)
    print(f"wrote {len(made)} charts to output/charts/")
    return 0


def _all(args: argparse.Namespace) -> int:
    for step in (_fetch, _extract, _analyse, _charts):
        start = time.perf_counter()
        step(args)
        print(f"  ({step.__name__.strip('_')}: {time.perf_counter() - start:.1f}s)")
    return 0


def _verify(args: argparse.Namespace) -> int:
    from pep_analysis import report_check  # noqa: PLC0415

    all_ok = True
    for document in config.CHECKED_DOCUMENTS:
        name = document.relative_to(config.REPO_ROOT).as_posix()
        if not document.exists():
            print(f"ERROR {name} does not exist")
            all_ok = False
            continue
        result = report_check.check_report(
            document,
            config.OUTPUT_DIR / "numbers.json",
            config.OUTPUT_DIR / "tables",
            fix=args.fix,
        )
        for err in result.errors:
            print(f"ERROR {name}: {err}")
        print(
            f"checked {result.checked_numbers} inline numbers and {result.checked_tables} "
            f"tables in {name}: {'OK' if result.ok else f'{len(result.errors)} problem(s)'}"
        )
        all_ok = all_ok and result.ok
    return 0 if all_ok else 1


def main(argv: list[str] | None = None) -> int:
    """Parse arguments and run the chosen command."""
    parser = argparse.ArgumentParser(
        prog="pep-analysis",
        description=f"Analyse python/peps at the pinned commit {config.PEPS_COMMIT}.",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("fetch", help="clone python/peps into data/peps and verify the pinned commit")
    sub.add_parser("extract", help="read headers and history at the pinned commit")
    sub.add_parser("analyse", help="compute tables, numbers.json and the cleaning log")
    sub.add_parser("charts", help="draw PNG charts from the tables")
    sub.add_parser("all", help="fetch, extract, analyse and charts")
    verify = sub.add_parser(
        "verify-report",
        help="check that numbers/tables in docs/report.md and README.md match output/",
    )
    verify.add_argument(
        "--fix", action="store_true", help="rewrite <!-- table:NAME --> blocks from output/"
    )
    args = parser.parse_args(argv)
    handlers = {
        "fetch": _fetch,
        "extract": _extract,
        "analyse": _analyse,
        "charts": _charts,
        "all": _all,
        "verify-report": _verify,
    }
    try:
        return handlers[args.command](args)
    except gitio.GitError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
