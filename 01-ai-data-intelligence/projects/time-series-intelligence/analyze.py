"""Naive seasonal forecasting and rolling anomaly demo on synthetic data."""
from __future__ import annotations
import numpy as np
import pandas as pd


def main() -> None:
    rng = np.random.default_rng(23)
    periods = 24 * 45
    timestamps = pd.date_range("2026-01-01", periods=periods, freq="h", tz="UTC")
    hour = np.arange(periods) % 24
    daily = 20 + 7 * np.sin(2 * np.pi * hour / 24)
    trend = np.linspace(0, 2, periods)
    values = daily + trend + rng.normal(0, 1.5, periods)
    values[[250, 251, 252]] += 18  # injected anomaly for demonstration
    frame = pd.DataFrame({"timestamp": timestamps, "value": values})
    frame["seasonal_naive"] = frame["value"].shift(24)
    frame["residual"] = frame["value"] - frame["seasonal_naive"]
    rolling_mean = frame["residual"].rolling(24, min_periods=12).mean()
    rolling_std = frame["residual"].rolling(24, min_periods=12).std()
    frame["anomaly"] = (frame["residual"] - rolling_mean).abs() > (3 * rolling_std)
    print("MAE vs seasonal naive:", round(float(frame["residual"].abs().mean()), 3))
    print("Flagged rows:", int(frame["anomaly"].sum()))
    frame.to_csv("timeseries_results.csv", index=False)
    print("Saved timeseries_results.csv")

if __name__ == "__main__":
    main()
