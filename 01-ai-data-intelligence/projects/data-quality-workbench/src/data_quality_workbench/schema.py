"""Configurable, row-level schema validation for tabular datasets."""
from __future__ import annotations

from datetime import datetime
import json
import math
from pathlib import Path
import re
from typing import Any

import pandas as pd

SUPPORTED_TYPES = {"string", "integer", "number", "boolean", "date"}


def load_schema(path: str | Path) -> dict[str, Any]:
    """Load and validate a JSON schema configuration."""
    schema_path = Path(path)
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid schema JSON at line {exc.lineno}: {exc.msg}") from exc

    if not isinstance(schema, dict) or not isinstance(schema.get("columns"), dict):
        raise ValueError("Schema must be an object containing a 'columns' object.")

    for column, rules in schema["columns"].items():
        if not isinstance(rules, dict):
            raise ValueError(f"Rules for column '{column}' must be an object.")
        expected_type = rules.get("type", "string")
        if expected_type not in SUPPORTED_TYPES:
            raise ValueError(
                f"Unsupported type '{expected_type}' for column '{column}'. "
                f"Choose from: {', '.join(sorted(SUPPORTED_TYPES))}."
            )
        if "allowed" in rules and not isinstance(rules["allowed"], list):
            raise ValueError(f"'allowed' for column '{column}' must be a JSON array.")
        if "regex" in rules:
            try:
                re.compile(rules["regex"])
            except (re.error, TypeError) as exc:
                raise ValueError(f"Invalid regex for column '{column}': {exc}") from exc
        if expected_type == "date" and not isinstance(rules.get("format"), str):
            raise ValueError(f"Date column '{column}' must define a strftime 'format'.")

    return schema


def validate_dataframe(
    frame: pd.DataFrame,
    schema: dict[str, Any],
) -> dict[str, Any]:
    """Validate a DataFrame and return a JSON-serializable issue report.

    Report row numbers are 1-based CSV line numbers (header is line 1).
    Validation never mutates the supplied DataFrame.
    """
    definitions = schema["columns"]
    issues: list[dict[str, Any]] = []

    def add_issue(
        code: str,
        column: str,
        message: str,
        *,
        row: int | None = None,
        value: Any = None,
    ) -> None:
        item: dict[str, Any] = {
            "code": code,
            "column": column,
            "message": message,
        }
        if row is not None:
            item["row"] = row
        if value is not None:
            item["value"] = _safe_value(value)
        issues.append(item)

    for column, rules in definitions.items():
        if column not in frame.columns:
            if rules.get("required", True):
                add_issue("missing_column", column, "Required column is absent from the dataset.")
            continue

        series = frame[column]
        null_mask = series.isna() | series.map(
            lambda value: isinstance(value, str) and not value.strip()
        )
        nullable = rules.get("nullable", True)

        if not nullable:
            for index in series.index[null_mask]:
                add_issue(
                    "null_not_allowed",
                    column,
                    "Value is empty but this column does not allow nulls.",
                    row=_csv_row_number(index, frame),
                )

        non_null = series[~null_mask]
        expected_type = rules.get("type", "string")
        for index, value in non_null.items():
            if not _matches_type(value, expected_type, rules):
                add_issue(
                    "invalid_type",
                    column,
                    f"Expected {expected_type}; received {type(value).__name__} value.",
                    row=_csv_row_number(index, frame),
                    value=value,
                )
                continue

            if "allowed" in rules and value not in rules["allowed"]:
                add_issue(
                    "value_not_allowed",
                    column,
                    "Value is not included in the configured allowed list.",
                    row=_csv_row_number(index, frame),
                    value=value,
                )

            if expected_type in {"integer", "number"}:
                numeric = float(value)
                if "min" in rules and numeric < rules["min"]:
                    add_issue(
                        "below_minimum", column,
                        f"Value is below the configured minimum ({rules['min']}).",
                        row=_csv_row_number(index, frame), value=value,
                    )
                if "max" in rules and numeric > rules["max"]:
                    add_issue(
                        "above_maximum", column,
                        f"Value is above the configured maximum ({rules['max']}).",
                        row=_csv_row_number(index, frame), value=value,
                    )

            if "regex" in rules and re.fullmatch(rules["regex"], str(value)) is None:
                add_issue(
                    "regex_mismatch",
                    column,
                    "Value does not match the configured regular expression.",
                    row=_csv_row_number(index, frame),
                    value=value,
                )

        if rules.get("unique", False):
            duplicate_mask = non_null.duplicated(keep="first")
            for index, value in non_null[duplicate_mask].items():
                add_issue(
                    "duplicate_value",
                    column,
                    "Value must be unique but appears more than once.",
                    row=_csv_row_number(index, frame),
                    value=value,
                )

    error_counts: dict[str, int] = {}
    for issue in issues:
        error_counts[issue["code"]] = error_counts.get(issue["code"], 0) + 1

    return {
        "dataset": schema.get("dataset"),
        "valid": len(issues) == 0,
        "issue_count": len(issues),
        "error_counts": error_counts,
        "issues": issues,
    }


def _matches_type(value: Any, expected_type: str, rules: dict[str, Any]) -> bool:
    if expected_type == "string":
        return isinstance(value, str)
    if expected_type == "integer":
        if isinstance(value, bool):
            return False
        try:
            number = float(value)
            return math.isfinite(number) and number.is_integer()
        except (TypeError, ValueError, OverflowError):
            return False
    if expected_type == "number":
        if isinstance(value, bool):
            return False
        try:
            return math.isfinite(float(value))
        except (TypeError, ValueError, OverflowError):
            return False
    if expected_type == "boolean":
        return isinstance(value, bool) or (
            isinstance(value, str) and value.strip().lower() in {"true", "false"}
        )
    if expected_type == "date":
        try:
            datetime.strptime(str(value), rules["format"])
            return True
        except (TypeError, ValueError):
            return False
    return False


def _csv_row_number(index: Any, frame: pd.DataFrame) -> int:
    """Convert a default RangeIndex to a CSV line number."""
    try:
        return int(frame.index.get_loc(index)) + 2
    except (TypeError, ValueError):
        return int(list(frame.index).index(index)) + 2


def _safe_value(value: Any) -> Any:
    if hasattr(value, "item"):
        value = value.item()
    if pd.isna(value):
        return None
    return value if isinstance(value, (str, int, float, bool)) else str(value)
