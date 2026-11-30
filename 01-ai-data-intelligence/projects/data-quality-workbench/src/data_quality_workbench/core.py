"""Reusable profiling and conservative cleaning primitives."""
from __future__ import annotations

from typing import Any
import pandas as pd


def profile_dataframe(df: pd.DataFrame) -> dict[str, Any]:
    """Return a JSON-serializable quality profile without mutating df."""
    columns: dict[str, Any] = {}
    for name in df.columns:
        series = df[name]
        non_null = series.dropna()
        columns[str(name)] = {
            "dtype": str(series.dtype),
            "missing_count": int(series.isna().sum()),
            "missing_pct": round(float(series.isna().mean() * 100), 2),
            "unique_count": int(series.nunique(dropna=True)),
            "duplicate_value_count": int(non_null.duplicated().sum()),
        }
        if pd.api.types.is_numeric_dtype(series):
            columns[str(name)].update({
                "min": _json_scalar(series.min()),
                "max": _json_scalar(series.max()),
                "mean": _json_scalar(series.mean()),
            })
    return {
        "row_count": int(len(df)),
        "column_count": int(len(df.columns)),
        "duplicate_row_count": int(df.duplicated().sum()),
        "columns": columns,
    }


def clean_dataframe(
    df: pd.DataFrame,
    *,
    drop_duplicate_rows: bool = True,
    trim_strings: bool = True,
) -> pd.DataFrame:
    """Return a cleaned copy. Missing values are intentionally not imputed."""
    result = df.copy(deep=True)
    if trim_strings:
        for name in result.select_dtypes(include=["object", "string"]).columns:
            result[name] = result[name].map(
                lambda value: value.strip() if isinstance(value, str) else value
            )
    if drop_duplicate_rows:
        result = result.drop_duplicates().reset_index(drop=True)
    return result


def _json_scalar(value: Any) -> Any:
    if pd.isna(value):
        return None
    if hasattr(value, "item"):
        return value.item()
    return value
