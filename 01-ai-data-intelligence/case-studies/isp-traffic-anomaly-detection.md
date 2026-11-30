# Case Pattern — ISP Traffic Anomaly Detection

## Decision
Help network operators identify unusual traffic behavior, capacity pressure, or possible service degradation.

## Useful data
Aggregated interface counters, throughput, latency, packet loss, device health, topology, maintenance windows, and incident labels where available.

## Baseline
Thresholds and seasonal profiles by device/interface/time-of-day. Operators' existing alerts are a useful comparison point.

## Candidate methods
Robust rolling statistics, seasonal decomposition, change-point detection, and unsupervised anomaly scoring. Correlate signals across devices before escalating.

## Evaluation
Measure alert precision, recall where incident labels exist, detection delay, false alerts per device/day, and operator usefulness.

## Privacy and security
Prefer aggregated operational telemetry. Restrict access to sensitive network data and never expose customer traffic contents in a learning repository.
