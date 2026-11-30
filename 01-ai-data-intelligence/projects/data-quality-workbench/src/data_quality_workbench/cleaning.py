"""Explicit, configuration-driven data cleaning operations."""
from __future__ import annotations

from typing import Any

import pandas as pd


def apply_cleaning_pipeline(
    frame: pd.DataFrame,
    config: dict[str, Any],
) -> tuple[pd.DataFrame, list[dict[str, Any]]]:
    """Apply only explicitly enabled cleaning operations to a copy."""
    result = frame.copy(deep=True)
    actions: list[dict[str, Any]] = []
    settings = config.get("cleaning", {})

    if settings.get("trim_strings", False):
        changed = 0
        for column in result.select_dtypes(include=["object", "string"]).columns:
            before = result[column].copy()
            result[column] = result[column].map(
                lambda value: value.strip() if isinstance(value, str) else value
            )
            changed += int((before != result[column]).fillna(False).sum())
        actions.append({"operation": "trim_strings", "changed_cells": changed})

    replacements = settings.get("replace_values", {})
    for column, mapping in replacements.items():
        if column not in result.columns:
            actions.append({
                "operation": "replace_values",
                "column": column,
                "status": "skipped_column_not_found",
                "changed_cells": 0,
            })
            continue
        before = result[column].copy()
        result[column] = result[column].replace(mapping)
        changed = int((before != result[column]).fillna(False).sum())
        actions.append({
            "operation": "replace_values",
            "column": column,
            "status": "applied",
            "changed_cells": changed,
        })

    fills = settings.get("fill_nulls", {})
    for column, replacement in fills.items():
        if column not in result.columns:
            actions.append({
                "operation": "fill_nulls",
                "column": column,
                "status": "skipped_column_not_found",
                "changed_cells": 0,
            })
            continue
        changed = int(result[column].isna().sum())
        result[column] = result[column].fillna(replacement)
        actions.append({
            "operation": "fill_nulls",
            "column": column,
            "status": "applied",
            "changed_cells": changed,
        })

    if settings.get("drop_duplicate_rows", False):
        before_count = len(result)
        result = result.drop_duplicates().reset_index(drop=True)
        actions.append({
            "operation": "drop_duplicate_rows",
            "removed_rows": before_count - len(result),
        })

    return result, actions
