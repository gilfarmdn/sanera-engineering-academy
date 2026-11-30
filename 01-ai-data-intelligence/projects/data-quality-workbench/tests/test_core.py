import pandas as pd

from data_quality_workbench.core import clean_dataframe, profile_dataframe


def test_profile_reports_missing_duplicates_and_numeric_stats():
    frame = pd.DataFrame({"name": ["A", "A", None], "score": [10, 10, 20]})
    report = profile_dataframe(frame)
    assert report["row_count"] == 3
    assert report["duplicate_row_count"] == 1
    assert report["columns"]["name"]["missing_count"] == 1
    assert report["columns"]["score"]["mean"] == 40 / 3


def test_clean_returns_copy_and_trims_strings_and_deduplicates():
    frame = pd.DataFrame({"name": [" Ada ", "Ada", "Lin"]})
    cleaned = clean_dataframe(frame)
    assert frame.iloc[0, 0] == " Ada "  # input is not mutated
    assert cleaned["name"].tolist() == ["Ada", "Lin"]


def test_clean_can_keep_duplicates():
    frame = pd.DataFrame({"x": [1, 1]})
    assert len(clean_dataframe(frame, drop_duplicate_rows=False)) == 2
