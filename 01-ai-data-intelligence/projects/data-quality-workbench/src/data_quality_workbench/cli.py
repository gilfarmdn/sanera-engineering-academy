"""Command-line interface for the Data Quality Workbench."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import pandas as pd

from .core import clean_dataframe, profile_dataframe


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Profile and conservatively clean a CSV file.")
    parser.add_argument("input", type=Path, help="Path to input CSV")
    parser.add_argument("--report", type=Path, default=Path("quality-report.json"))
    parser.add_argument("--cleaned", type=Path, help="Optional path for cleaned CSV output")
    parser.add_argument("--keep-duplicates", action="store_true")
    parser.add_argument("--keep-whitespace", action="store_true")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if not args.input.is_file():
        raise SystemExit(f"Input file not found: {args.input}")

    frame = pd.read_csv(args.input)
    report = profile_dataframe(frame)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    if args.cleaned:
        cleaned = clean_dataframe(
            frame,
            drop_duplicate_rows=not args.keep_duplicates,
            trim_strings=not args.keep_whitespace,
        )
        args.cleaned.parent.mkdir(parents=True, exist_ok=True)
        cleaned.to_csv(args.cleaned, index=False)

    print(json.dumps({
        "input": str(args.input),
        "rows": report["row_count"],
        "columns": report["column_count"],
        "duplicate_rows": report["duplicate_row_count"],
        "report": str(args.report),
        "cleaned_output": str(args.cleaned) if args.cleaned else None,
    }, indent=2))


if __name__ == "__main__":
    main()
