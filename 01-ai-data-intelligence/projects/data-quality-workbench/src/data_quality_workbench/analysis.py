"""Statistical outlier and date anomaly analysis."""
from __future__ import annotations

from datetime import date
from typing import Any

import pandas as pd


def analyze_outliers(
    frame: pd.DataFrame,
    config: dict[str, Any],
) -> dict[str, Any]:
    """Detect numeric outliers using configured IQR or Z-score rules."""
    issues: list[dict[str, Any]] = []
    results: dict[str, Any] = {}
    columns = config.get("outliers", {}).get("columns", {})

    for column, rules in columns.items():
        if column not in frame.columns:
            results[column] = {"status": "skipped", "reason": "column_not_found"}
            continue

        values = pd.to_numeric(frame[column], errors="coerce")
        valid = values.dropna()
        method = rules.get("method", "iqr")
        min_samples = int(rules.get("min_samples", 4))
        if len(valid) < min_samples:
            results[column] = {
                "status": "skipped",
                "reason": "insufficient_numeric_samples",
                "sample_count": int(len(valid)),
            }
            continue

        if method == "iqr":
            multiplier = float(rules.get("factor", 1.5))
            q1 = float(valid.quantile(0.25))
            q3 = float(valid.quantile(0.75))
            spread = q3 - q1
            lower = q1 - multiplier * spread
            upper = q3 + multiplier * spread
            mask = (values < lower) | (values > upper)
        elif method == "zscore":
            threshold = float(rules.get("threshold", 3.0))
            mean = float(valid.mean())
            std = float(valid.std(ddof=0))
            if std == 0:
                results[column] = {
                    "status": "skipped",
                    "reason": "zero_standard_deviation",
                    "sample_count": int(len(valid)),
                }
                continue
            scores = (values - mean).abs() / std
            lower, upper = mean - threshold * std, mean + threshold * std
            mask = scores > threshold
        else:
            raise ValueError(f"Unsupported outlier method '{method}' for '{column}'.")

        detected = 0
        for position, (index, value) in enumerate(values.items()):
            if pd.notna(value) and bool(mask.loc[index]):
                detected += 1
                issues.append({
                    "code": "numeric_outlier",
                    "column": column,
                    "row": position + 2,
                    "value": _json_number(value),
                    "method": method,
                    "lower_bound": _json_number(lower),
                    "upper_bound": _json_number(upper),
                })

        results[column] = {
            "status": "analyzed",
            "method": method,
            "sample_count": int(len(valid)),
            "outlier_count": detected,
            "lower_bound": _json_number(lower),
            "upper_bound": _json_number(upper),
        }

    return {"outlier_summary": results, "outlier_issues": issues}


def analyze_dates(
    frame: pd.DataFrame,
    config: dict[str, Any],
    *,
    as_of: str | None = None,
) -> dict[str, Any]:
    """Detect invalid, future, and too-old dates using explicit date rules."""
    issues: list[dict[str, Any]] = []
    results: dict[str, Any] = {}
    columns = config.get("dates", {}).get("columns", {})
    reference_date = pd.Timestamp(as_of or date.today().isoformat()).normalize()

    for column, rules in columns.items():
        if column not in frame.columns:
            results[column] = {"status": "skipped", "reason": "column_not_found"}
            continue

        parsed = pd.to_datetime(
            frame[column],
            format=rules.get("format"),
            errors="coerce",
        )
        invalid_count = 0
        future_count = 0
        old_count = 0
        for position, (index, value) in enumerate(frame[column].items()):
            parsed_value = parsed.loc[index]
            if pd.isna(value) or (isinstance(value, str) and not value.strip()):
                continue
            if pd.isna(parsed_value):
                invalid_count += 1
                issues.append({
                    "code": "invalid_date",
                    "column": column,
                    "row": position + 2,
                    "value": str(value),
                })
                continue

            if rules.get("not_after") == "today":
                if parsed_value.normalize() > reference_date:
                    future_count += 1
                    issues.append({
                        "code": "future_date",
                        "column": column,
                        "row": position + 2,
                        "value": parsed_value.isoformat(),
                        "reference_date": reference_date.date().isoformat(),
                    })

            if rules.get("not_before"):
                earliest = pd.Timestamp(rules["not_before"])
                if parsed_value.normalize() < earliest.normalize():
                    old_count += 1
                    issues.append({
                        "code": "date_before_minimum",
                        "column": column,
                        "row": position + 2,
                        "value": parsed_value.isoformat(),
                        "minimum_date": earliest.date().isoformat(),
                    })

        results[column] = {
            "status": "analyzed",
            "invalid_date_count": invalid_count,
            "future_date_count": future_count,
            "before_minimum_count": old_count,
        }

    return {"date_summary": results, "date_issues": issues}


def run_analysis(
    frame: pd.DataFrame,
    config: dict[str, Any],
    *,
    as_of: str | None = None,
) -> dict[str, Any]:
    """Run configured quality analyses without modifying the source frame."""
    outliers = analyze_outliers(frame, config)
    dates = analyze_dates(frame, config, as_of=as_of)
    issues = outliers["outlier_issues"] + dates["date_issues"]
    return {
        "issue_count": len(issues),
        "issues": issues,
        "outlier_summary": outliers["outlier_summary"],
        "date_summary": dates["date_summary"],
    }


def _json_number(value: Any) -> float | None:
    if pd.isna(value):
        return None
    return float(value)
