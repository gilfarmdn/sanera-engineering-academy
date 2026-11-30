import pandas as pd

from data_quality_workbench.cleaning import apply_cleaning_pipeline


def test_pipeline_applies_only_explicit_actions_and_returns_copy():
    frame = pd.DataFrame({
        "name": [" Ada ", "Lin", None],
        "region": ["N", "S", "N"],
        "amount": [None, 10, 20],
    })
    cleaned, actions = apply_cleaning_pipeline(frame, {
        "cleaning": {
            "trim_strings": True,
            "replace_values": {"region": {"N": "North"}},
            "fill_nulls": {"amount": 0},
            "drop_duplicate_rows": False,
        }
    })
    assert cleaned.loc[0, "name"] == "Ada"
    assert cleaned.loc[0, "region"] == "North"
    assert cleaned.loc[0, "amount"] == 0
    assert frame.loc[0, "name"] == " Ada "
    assert len(actions) == 3


def test_pipeline_can_drop_duplicates_when_enabled():
    frame = pd.DataFrame({"value": [1, 1, 2]})
    cleaned, actions = apply_cleaning_pipeline(
        frame, {"cleaning": {"drop_duplicate_rows": True}}
    )
    assert cleaned["value"].tolist() == [1, 2]
    assert actions[0]["removed_rows"] == 1
