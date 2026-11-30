"""Practice: detect injected anomalies using a rolling robust baseline."""
from __future__ import annotations
import numpy as np
import pandas as pd


def detect_anomalies(values: pd.Series, window: int = 24, threshold: float = 3.5) -> pd.Series:
    median = values.rolling(window, min_periods=max(5, window // 3)).median()
    deviation = (values - median).abs()
    mad = deviation.rolling(window, min_periods=max(5, window // 3)).median()
    robust_score = 0.6745 * deviation / mad.replace(0, np.nan)
    return robust_score > threshold


def main() -> None:
    rng = np.random.default_rng(7)
    values = pd.Series(50 + rng.normal(0, 2, 500))
    values.iloc[[120, 121, 360]] += [18, -20, 25]
    flags = detect_anomalies(values)
    result = pd.DataFrame({"value": values, "is_anomaly": flags.fillna(False)})
    result.to_csv("anomaly_lab_results.csv", index=False)
    print("Anomalies flagged:", int(result["is_anomaly"].sum()))
    print("Saved anomaly_lab_results.csv")

if __name__ == "__main__":
    main()
