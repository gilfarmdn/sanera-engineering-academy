"""Distribution, cardinality, and correlation profiling."""
from __future__ import annotations

from itertools import combinations
from typing import Any

import pandas as pd


def profile_dataset(
    frame: pd.DataFrame,
    *,
    top_n: int = 5,
    high_cardinality_ratio: float = 0.8,
    correlation_threshold: float = 0.85,
    min_correlation_samples: int = 3,
) -> dict[str, Any]:
    """Build deeper numeric/categorical profiles and pairwise correlations.

    Category labels are included only for columns with at most 50 distinct
    non-null values. The input DataFrame is never modified.
    """
    if top_n < 1:
        raise ValueError("top_n must be at least 1.")
    if not 0 <= high_cardinality_ratio <= 1:
        raise ValueError("high_cardinality_ratio must be between 0 and 1.")
    if not 0 < correlation_threshold <= 1:
        raise ValueError("correlation_threshold must be between 0 and 1.")
    if min_correlation_samples < 2:
        raise ValueError("min_correlation_samples must be at least 2.")

    numeric: dict[str, Any] = {}
    categorical: dict[str, Any] = {}
    alerts: list[dict[str, Any]] = []
    row_count = len(frame)

    for name in frame.columns:
        series = frame[name]
        key = str(name)
        non_null = series.dropna()
        unique_count = int(non_null.nunique())
        unique_ratio = float(unique_count / len(non_null)) if len(non_null) else 0.0

        if pd.api.types.is_numeric_dtype(series) and not pd.api.types.is_bool_dtype(series):
            values = pd.to_numeric(series, errors="coerce").dropna()
            if values.empty:
                numeric[key] = {"status": "no_numeric_values", "sample_count": 0}
                continue

            quantiles = values.quantile([0.25, 0.5, 0.75, 0.9, 0.95]).to_dict()
            std = values.std(ddof=1)
            skew = values.skew() if len(values) >= 3 else None
            numeric[key] = {
                "status": "analyzed",
                "sample_count": int(len(values)),
                "mean": _number(values.mean()),
                "median": _number(values.median()),
                "std": _number(std),
                "variance": _number(values.var(ddof=1)),
                "skewness": _number(skew),
                "quantiles": {str(q): _number(value) for q, value in quantiles.items()},
                "zero_count": int((values == 0).sum()),
                "negative_count": int((values < 0).sum()),
                "constant": bool(values.nunique() <= 1),
            }
            if values.nunique() <= 1:
                alerts.append({"code": "constant_numeric_column", "column": key})
            if len(non_null) and unique_ratio >= high_cardinality_ratio and unique_count > 1:
                alerts.append({
                    "code": "high_cardinality_column",
                    "column": key,
                    "unique_ratio": round(unique_ratio, 4),
                })
        else:
            counts = non_null.value_counts(dropna=True)
            categorical[key] = {
                "status": "analyzed",
                "sample_count": int(len(non_null)),
                "unique_count": unique_count,
                "unique_ratio": round(unique_ratio, 4),
                "constant": bool(unique_count == 1 and len(non_null) > 0),
                "top_values": [
                    {"value": _safe_label(value), "count": int(count)}
                    for value, count in counts.head(top_n).items()
                ] if unique_count <= 50 else [],
            }
            if unique_count == 1 and len(non_null) > 0:
                alerts.append({"code": "constant_categorical_column", "column": key})
            if len(non_null) and unique_ratio >= high_cardinality_ratio and unique_count > 1:
                alerts.append({
                    "code": "high_cardinality_column",
                    "column": key,
                    "unique_ratio": round(unique_ratio, 4),
                })

    numeric_columns = [
        name for name in frame.columns
        if pd.api.types.is_numeric_dtype(frame[name])
        and not pd.api.types.is_bool_dtype(frame[name])
    ]
    correlations: list[dict[str, Any]] = []
    for left, right in combinations(numeric_columns, 2):
        pair = frame[[left, right]].apply(pd.to_numeric, errors="coerce").dropna()
        if len(pair) < min_correlation_samples:
            continue
        coefficient = pair.iloc[:, 0].corr(pair.iloc[:, 1])
        if pd.isna(coefficient) or abs(float(coefficient)) < correlation_threshold:
            continue
        correlations.append({
            "column_a": str(left),
            "column_b": str(right),
            "coefficient": round(float(coefficient), 6),
            "sample_count": int(len(pair)),
            "strength": "strong",
        })

    return {
        "numeric": numeric,
        "categorical": categorical,
        "strong_correlations": correlations,
        "alerts": alerts,
        "alert_count": len(alerts),
        "settings": {
            "top_n": top_n,
            "high_cardinality_ratio": high_cardinality_ratio,
            "correlation_threshold": correlation_threshold,
            "min_correlation_samples": min_correlation_samples,
        },
    }


def _number(value: Any) -> float | None:
    if value is None or pd.isna(value):
        return None
    return float(value)


def _safe_label(value: Any) -> str:
    if hasattr(value, "isoformat"):
        return str(value.isoformat())
    return str(value)
