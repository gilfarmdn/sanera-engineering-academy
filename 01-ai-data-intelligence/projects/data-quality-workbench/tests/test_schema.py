import json

import pandas as pd
import pytest

from data_quality_workbench.schema import load_schema, validate_dataframe


def test_validation_reports_multiple_rule_violations():
    frame = pd.DataFrame({
        "order_id": ["ORD-0001", "bad-id", "ORD-0001"],
        "order_date": ["2026-01-01", "not-a-date", "2026-01-03"],
        "region": ["East", "Unknown", "West"],
        "quantity": [2, 0, 3],
        "unit_price": [10.5, -1.0, 20.0],
    })
    schema = {
        "dataset": "test",
        "columns": {
            "order_id": {"type": "string", "nullable": False, "unique": True,
                         "regex": "^ORD-[0-9]{4}$"},
            "order_date": {"type": "date", "format": "%Y-%m-%d", "nullable": False},
            "region": {"type": "string", "allowed": ["East", "West"]},
            "quantity": {"type": "integer", "min": 1},
            "unit_price": {"type": "number", "min": 0},
        },
    }

    report = validate_dataframe(frame, schema)
    codes = {issue["code"] for issue in report["issues"]}

    assert report["valid"] is False
    assert report["issue_count"] >= 6
    assert {"regex_mismatch", "duplicate_value", "invalid_type",
            "value_not_allowed", "below_minimum"} <= codes


def test_missing_required_column_is_reported():
    report = validate_dataframe(
        pd.DataFrame({"name": ["A"]}),
        {"columns": {"id": {"required": True, "type": "string"}}},
    )
    assert report["issues"][0]["code"] == "missing_column"


def test_blank_value_is_null_for_non_nullable_column():
    report = validate_dataframe(
        pd.DataFrame({"name": ["   "]}),
        {"columns": {"name": {"type": "string", "nullable": False}}},
    )
    assert report["issues"][0]["code"] == "null_not_allowed"


def test_load_schema_rejects_unknown_type(tmp_path):
    schema_file = tmp_path / "schema.json"
    schema_file.write_text(
        json.dumps({"columns": {"amount": {"type": "currency"}}}),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="Unsupported type"):
        load_schema(schema_file)


def test_validation_does_not_mutate_input():
    frame = pd.DataFrame({"quantity": [1, 0]})
    before = frame.copy(deep=True)
    validate_dataframe(frame, {"columns": {"quantity": {"type": "integer", "min": 1}}})
    pd.testing.assert_frame_equal(frame, before)
