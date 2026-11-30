"""Experiment: compare raw and conservatively cleaned dataset profiles."""
from __future__ import annotations
import json
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parents[2] / "projects" / "data-quality-workbench"
sys.path.insert(0, str(PROJECT / "src"))
import pandas as pd
from data_quality_workbench.core import clean_dataframe, profile_dataframe


def main() -> None:
    source = PROJECT / "sample_data" / "messy_sales.csv"
    raw = pd.read_csv(source)
    cleaned = clean_dataframe(raw)
    result = {
        "experiment": "conservative-cleaning-impact",
        "input": str(source),
        "raw_profile": profile_dataframe(raw),
        "cleaned_profile": profile_dataframe(cleaned),
        "cleaning_policy": ["trim string whitespace", "remove exact duplicate rows"],
        "not_performed": ["imputation", "outlier removal", "business-rule correction"],
    }
    output = Path(__file__).with_name("results.json")
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved experiment result: {output}")


if __name__ == "__main__":
    main()
