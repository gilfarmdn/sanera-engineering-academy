import pandas as pd
import pytest

from data_quality_workbench.profiling import profile_dataset


def test_numeric_profile_includes_distribution_and_zero_counts():
    frame = pd.DataFrame({"amount": [-2, 0, 2, 4, 6]})
    result = profile_dataset(frame)
    amount = result["numeric"]["amount"]
    assert amount["sample_count"] == 5
    assert amount["median"] == 2
    assert amount["zero_count"] == 1
    assert amount["negative_count"] == 1
    assert amount["quantiles"]["0.5"] == 2


def test_categorical_profile_reports_top_values_and_cardinality():
    frame = pd.DataFrame({"region": ["East", "West", "East", None]})
    result = profile_dataset(frame, top_n=2)
    region = result["categorical"]["region"]
    assert region["unique_count"] == 2
    assert region["top_values"][0] == {"value": "East", "count": 2}


def test_constant_columns_are_flagged():
    frame = pd.DataFrame({"fixed": [7, 7, 7], "label": ["x", "x", "x"]})
    result = profile_dataset(frame)
    assert {item["code"] for item in result["alerts"]} >= {
        "constant_numeric_column", "constant_categorical_column"
    }


def test_strong_correlation_is_reported():
    frame = pd.DataFrame({"x": [1, 2, 3, 4], "y": [2, 4, 6, 8], "z": [4, 1, 3, 2]})
    result = profile_dataset(frame, correlation_threshold=0.9)
    assert result["strong_correlations"][0]["column_a"] == "x"
    assert result["strong_correlations"][0]["column_b"] == "y"
    assert result["strong_correlations"][0]["coefficient"] == 1.0


def test_high_cardinality_and_input_immutability():
    frame = pd.DataFrame({"id": ["a", "b", "c", "d"]})
    before = frame.copy(deep=True)
    result = profile_dataset(frame, high_cardinality_ratio=0.75)
    assert any(item["code"] == "high_cardinality_column" for item in result["alerts"])
    pd.testing.assert_frame_equal(frame, before)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"top_n": 0},
        {"high_cardinality_ratio": 1.5},
        {"correlation_threshold": 0},
        {"min_correlation_samples": 1},
    ],
)
def test_invalid_profile_settings_raise(kwargs):
    with pytest.raises(ValueError):
        profile_dataset(pd.DataFrame({"x": [1, 2, 3]}), **kwargs)
