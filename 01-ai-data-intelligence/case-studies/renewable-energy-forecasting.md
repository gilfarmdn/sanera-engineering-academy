# Case Pattern — Renewable Energy Forecasting

## Decision
Estimate near-term solar or wind generation to support planning, storage, or operational awareness.

## Useful data
- Historical generation with timestamps and unit metadata.
- Weather observations and forecasts available at prediction time.
- Plant capacity, outages, curtailment, and maintenance events.
- Location and system configuration.

## Baselines
Persistence forecast and a seasonal/time-of-day baseline. Compare all advanced methods against these.

## Candidate methods
Linear/tree-based regression, gradient boosting, and time-series models. Add deep learning only when data volume and temporal complexity justify it.

## Evaluation
Use chronological holdout, MAE/RMSE, normalized error where appropriate, and performance by weather regime/horizon. Avoid leakage from realized future weather.

## Operational concerns
Monitor data freshness, sensor/inverter outages, capacity changes, and forecast drift. Communicate uncertainty; a point forecast is not a guarantee.
