"""Command-line interface for the Data Quality Workbench."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from .core import clean_dataframe, profile_dataframe
from .schema import load_schema, validate_dataframe


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Profile, validate, and conservatively clean a CSV file."
    )
    parser.add_argument("input", type=Path, help="Path to input CSV")
    parser.add_argument("--schema", type=Path, help="Optional JSON schema configuration")
    parser.add_argument("--report", type=Path, default=Path("quality-report.json"))
    parser.add_argument("--cleaned", type=Path, help="Optional path for cleaned CSV output")
    parser.add_argument("--keep-duplicates", action="store_true")
    parser.add_argument("--keep-whitespace", action="store_true")
    parser.add_argument(
        "--fail-on-validation-errors",
        action="store_true",
        help="Exit with status 1 when schema validation reports issues.",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if not args.input.is_file():
        raise SystemExit(f"Input file not found: {args.input}")

    try:
        frame = pd.read_csv(args.input)
    except (OSError, UnicodeError, pd.errors.ParserError) as exc:
        raise SystemExit(f"Could not read input CSV: {exc}") from exc

    report = {"profile": profile_dataframe(frame)}
    validation = None
    if args.schema:
        if not args.schema.is_file():
            raise SystemExit(f"Schema file not found: {args.schema}")
        try:
            schema = load_schema(args.schema)
        except (OSError, ValueError) as exc:
            raise SystemExit(f"Could not load schema: {exc}") from exc
        validation = validate_dataframe(frame, schema)
        report["validation"] = validation

    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    if args.cleaned:
        cleaned = clean_dataframe(
            frame,
            drop_duplicate_rows=not args.keep_duplicates,
            trim_strings=not args.keep_whitespace,
        )
        args.cleaned.parent.mkdir(parents=True, exist_ok=True)
        cleaned.to_csv(args.cleaned, index=False)

    summary = {
        "input": str(args.input),
        "rows": report["profile"]["row_count"],
        "columns": report["profile"]["column_count"],
        "duplicate_rows": report["profile"]["duplicate_row_count"],
        "report": str(args.report),
        "cleaned_output": str(args.cleaned) if args.cleaned else None,
    }
    if validation is not None:
        summary["valid"] = validation["valid"]
        summary["validation_issues"] = validation["issue_count"]
    print(json.dumps(summary, indent=2))

    if args.fail_on_validation_errors and validation and not validation["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
