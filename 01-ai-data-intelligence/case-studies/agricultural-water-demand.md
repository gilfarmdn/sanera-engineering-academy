# Case Pattern — Agricultural Water Demand

## Decision
When and how much should a field be irrigated, subject to crop stage, soil, weather, water availability, and local practice?

## Useful data
- Soil moisture and field observations with calibration notes.
- Rainfall, temperature, humidity, wind, and forecast data.
- Crop type, planting date, growth stage, soil characteristics.
- Field geometry and irrigation events.
- Satellite-derived vegetation or surface indicators, with acquisition date and cloud/resolution limitations.

## Baseline first
Compare against the farmer's current schedule or a transparent rule-based approach. A model that does not outperform a useful baseline may not justify its complexity.

## Candidate methods
- Water-balance or agronomic rules where parameters are available.
- Regression for near-term demand estimates.
- Time-series models when enough consistent history exists.
- Anomaly detection for sensor faults or unexpected consumption.

## Evaluation
Measure forecast error and, in field trials, water use and crop outcomes. Account for weather, field differences, and intervention design. Do not infer water savings from model accuracy alone.

## Human factors and risks
Recommendations should be explainable and reviewable. Sensor placement, calibration, soil variability, and irrigation infrastructure can dominate model quality.
