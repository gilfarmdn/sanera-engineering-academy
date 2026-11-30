# Project — Time-Series Intelligence

## Status
Runnable starter: deterministic synthetic telemetry, seasonal-naive residuals, rolling anomaly flags, and CSV output.

## Run
```bash
python -m venv .venv
# activate the environment
pip install -r requirements.txt
python analyze.py
```

The script writes `timeseries_results.csv` in the current working directory.

## Method
This is a teaching baseline, not a production forecasting model. It demonstrates time-indexed data, a 24-hour seasonal naive reference, residual analysis, and rolling threshold flags.

## Next
Use chronological train/validation/test windows; compare against seasonal naive; evaluate MAE/RMSE by horizon; handle missing intervals; inspect false alarms; add uncertainty and data freshness monitoring.
