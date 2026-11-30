import pandas as pd

from data_quality_workbench.analysis import analyze_dates, analyze_outliers, run_analysis


def test_iqr_detects_extreme_numeric_value():
    frame = pd.DataFrame({"amount": [10, 11, 12, 10, 11, 500]})
    result = analyze_outliers(frame, {
        "outliers": {"columns": {"amount": {"method": "iqr", "factor": 1.5}}}
    })
    assert result["outlier_summary"]["amount"]["outlier_count"] == 1
    assert result["outlier_issues"][0]["row"] == 7


def test_zscore_skips_constant_series():
    frame = pd.DataFrame({"value": [5, 5, 5, 5]})
    result = analyze_outliers(frame, {
        "outliers": {"columns": {"value": {"method": "zscore"}}}
    })
    assert result["outlier_summary"]["value"]["reason"] == "zero_standard_deviation"


def test_unknown_outlier_method_fails_loudly():
    frame = pd.DataFrame({"value": [1, 2, 3, 4]})
    try:
        analyze_outliers(frame, {
            "outliers": {"columns": {"value": {"method": "magic"}}}
        })
    except ValueError as exc:
        assert "Unsupported outlier method" in str(exc)
    else:
        raise AssertionError("Expected unsupported method to raise ValueError")


def test_date_anomalies_detect_invalid_future_and_too_old():
    frame = pd.DataFrame({
        "created_at": ["2026-01-01", "not-a-date", "2030-01-01", "2010-01-01"]
    })
    result = analyze_dates(frame, {
        "dates": {"columns": {"created_at": {
            "format": "%Y-%m-%d",
            "not_after": "today",
            "not_before": "2020-01-01"
        }}}
    }, as_of="2026-06-01")
    codes = [issue["code"] for issue in result["date_issues"]]
    assert codes == ["invalid_date", "future_date", "date_before_minimum"]


def test_analysis_does_not_modify_input():
    frame = pd.DataFrame({"amount": [1, 2, 3, 100]})
    before = frame.copy(deep=True)
    run_analysis(frame, {"outliers": {"columns": {"amount": {"method": "iqr"}}}})
    pd.testing.assert_frame_equal(frame, before)
