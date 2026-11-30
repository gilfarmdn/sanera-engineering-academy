# Project — Time-Series Intelligence

## Goal
Build a service that forecasts a measurable time series and flags unusual behavior.

## Candidate domains
Solar generation, electricity consumption, water usage, ISP traffic, inventory demand, or agricultural sensor measurements.

## MVP
- Ingest timestamped observations.
- Validate ordering, frequency, gaps, and units.
- Visualize trend and seasonality.
- Compare naive forecast with one statistical or ML method.
- Detect unusual residuals or rule-based anomalies.
- Expose forecasts and alerts through an API or dashboard.

## Milestones
1. Document sampling frequency and forecast horizon.
2. Create chronological train/validation/test windows.
3. Build naive seasonal baseline.
4. Evaluate with MAE/RMSE or domain-specific metrics.
5. Add anomaly detection and review examples.
6. Deploy and monitor input freshness and forecast error.

## Acceptance criteria
- No future information leaks into features.
- Missing intervals are handled explicitly.
- Baseline is retained for comparison.
- Alerts include reason, timestamp, and severity.
- Forecast uncertainty or limitations are communicated.

## Stretch
Add weather/calendar covariates, online monitoring, and retraining triggers.
