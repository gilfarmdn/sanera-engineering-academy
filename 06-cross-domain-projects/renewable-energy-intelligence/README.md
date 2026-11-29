# Case — Renewable Energy Intelligence

## Problem hypothesis
Small energy operators or facility managers may need better visibility into generation, consumption, and equipment anomalies. Interview a target operator before selecting a forecasting or optimization feature.

## MVP outcome
A data pipeline and dashboard that show energy time series, basic forecasts, and explainable anomaly flags.

## Build sequence
1. Choose a specific setting: rooftop solar, microgrid, or facility energy monitoring.
2. Obtain a public or synthetic time-series dataset and document its provenance.
3. Build data validation and a baseline dashboard.
4. Establish naive forecasting baselines before testing ML.
5. Add weather or geospatial context if it improves the model.
6. Detect unusual production/consumption patterns and provide interpretable evidence.
7. Evaluate forecast error and alert usefulness on a held-out time period.

## Candidate stack
Python, Pandas, scikit-learn or PyTorch as justified, PostgreSQL, FastAPI, and a dashboard.

## Evaluation
Report MAE/RMSE or other appropriate forecast metrics against a baseline, specify the forecast horizon, avoid data leakage, and document missing-data behavior. Do not claim energy savings without a measured intervention.

## Extension
Integrate inverter or smart-meter telemetry through MQTT after validating the software workflow.
