"""Command-line interface for the Data Quality Workbench."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import pandas as pd

from .analysis import run_analysis
from .cleaning import apply_cleaning_pipeline
from .core import clean_dataframe, profile_dataframe
from .dashboard import render_html_report
from .profiling import profile_dataset
from .schema import load_schema, validate_dataframe


def _load_analysis_config(path: Path) -> dict[str, Any]:
    try:
        config = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid analysis config JSON at line {exc.lineno}: {exc.msg}") from exc
    if not isinstance(config, dict):
        raise ValueError("Analysis config must be a JSON object.")
    for section in ("outliers", "dates", "cleaning"):
        if section in config and not isinstance(config[section], dict):
            raise ValueError(f"'{section}' must be a JSON object.")
    return config


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Profile, validate, analyze, and conservatively clean CSV or PostgreSQL data."
    )
    parser.add_argument("input", nargs="?", type=Path, help="Path to input CSV")
    parser.add_argument("--postgresql-table", help="Read a PostgreSQL table as schema.table")
    parser.add_argument(
        "--postgresql-env",
        default="DQW_POSTGRESQL_URL",
        help="Environment variable containing the PostgreSQL connection URL "
        "(default: DQW_POSTGRESQL_URL).",
    )
    parser.add_argument(
        "--postgresql-sample-rows",
        type=int,
        default=10_000,
        help="Maximum number of PostgreSQL rows to read (default: 10000).",
    )
    parser.add_argument("--schema", type=Path, help="Optional JSON schema configuration")
    parser.add_argument("--analysis-config", type=Path, help="Outlier, date, and cleaning rules")
    parser.add_argument("--report", type=Path, default=Path("quality-report.json"))
    parser.add_argument("--html", type=Path, help="Optional HTML dashboard output")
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
    if bool(args.input) == bool(args.postgresql_table):
        raise SystemExit("Provide exactly one source: a CSV input path or --postgresql-table.")

    if args.postgresql_table:
        from .postgres import load_postgresql_table

        try:
            frame, source = load_postgresql_table(
                table=args.postgresql_table,
                connection_env=args.postgresql_env,
                sample_rows=args.postgresql_sample_rows,
            )
        except (RuntimeError, ValueError) as exc:
            raise SystemExit(str(exc)) from exc
    else:
        if not args.input.is_file():
            raise SystemExit(f"Input file not found: {args.input}")
        try:
            frame = pd.read_csv(args.input)
        except (OSError, UnicodeError, pd.errors.ParserError) as exc:
            raise SystemExit(f"Could not read input CSV: {exc}") from exc
        source = {"type": "csv", "path": str(args.input)}

    report: dict[str, Any] = {
        "source": source,
        "profile": profile_dataframe(frame),
        "deep_profile": profile_dataset(frame),
    }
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

    config: dict[str, Any] = {}
    if args.analysis_config:
        if not args.analysis_config.is_file():
            raise SystemExit(f"Analysis config not found: {args.analysis_config}")
        try:
            config = _load_analysis_config(args.analysis_config)
        except (OSError, ValueError) as exc:
            raise SystemExit(f"Could not load analysis config: {exc}") from exc
        report["analysis"] = run_analysis(frame, config)

    if args.cleaned:
        if args.analysis_config:
            cleaning_config = dict(config.get("cleaning", {}))
            if args.keep_duplicates:
                cleaning_config["drop_duplicate_rows"] = False
            if args.keep_whitespace:
                cleaning_config["trim_strings"] = False
            cleaned, actions = apply_cleaning_pipeline(
                frame, {"cleaning": cleaning_config}
            )
        else:
            cleaned = clean_dataframe(
                frame,
                drop_duplicate_rows=not args.keep_duplicates,
                trim_strings=not args.keep_whitespace,
            )
            actions = []
        report["cleaning"] = {"actions": actions}
        args.cleaned.parent.mkdir(parents=True, exist_ok=True)
        cleaned.to_csv(args.cleaned, index=False)

    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(
        json.dumps(report, indent=2, ensure_ascii=False, default=str),
        encoding="utf-8",
    )
    if args.html:
        render_html_report(report, args.html)

    summary = {
        "source": source,
        "rows": report["profile"]["row_count"],
        "columns": report["profile"]["column_count"],
        "duplicate_rows": report["profile"]["duplicate_row_count"],
        "profile_alerts": report["deep_profile"]["alert_count"],
        "strong_correlations": len(report["deep_profile"]["strong_correlations"]),
        "report": str(args.report),
        "html_dashboard": str(args.html) if args.html else None,
        "cleaned_output": str(args.cleaned) if args.cleaned else None,
    }
    if validation is not None:
        summary["valid"] = validation["valid"]
        summary["validation_issues"] = validation["issue_count"]
    if "analysis" in report:
        summary["analysis_issues"] = report["analysis"]["issue_count"]
    print(json.dumps(summary, indent=2))

    if args.fail_on_validation_errors and validation and not validation["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
