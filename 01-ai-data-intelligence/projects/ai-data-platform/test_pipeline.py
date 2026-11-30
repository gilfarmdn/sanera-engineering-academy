from pathlib import Path
import pandas as pd
import pytest
from pipeline import run_pipeline


def test_pipeline_is_idempotent_and_updates_existing_records(tmp_path: Path):
    source = tmp_path / "input.csv"
    database = tmp_path / "warehouse.sqlite"
    pd.DataFrame([
        {"record_id": "a", "value": 10},
        {"record_id": "b", "value": 20},
    ]).to_csv(source, index=False)
    assert run_pipeline(source, database) == 2
    pd.DataFrame([
        {"record_id": "a", "value": 15},
        {"record_id": "c", "value": 30},
    ]).to_csv(source, index=False)
    assert run_pipeline(source, database) == 3


def test_pipeline_rejects_duplicate_record_ids(tmp_path: Path):
    source = tmp_path / "duplicate.csv"
    pd.DataFrame([{"record_id": "x"}, {"record_id": "x"}]).to_csv(source, index=False)
    with pytest.raises(ValueError, match="unique"):
        run_pipeline(source, tmp_path / "db.sqlite")
