# Industrial Equipment Monitor

## Goal
Detect abnormal operating patterns from vibration, temperature, or current measurements.

## MVP
Replay sample/synthetic signals, calculate rolling features, flag unusual windows, and expose a maintenance-oriented event log.

## Milestones
1. Define asset, sensor, sample rate, and operating state.
2. Generate or collect labeled baseline and abnormal windows.
3. Implement signal-quality checks and simple threshold baseline.
4. Compare statistical/ML anomaly scores.
5. Add alert acknowledgement and false-alarm review.

## Acceptance
Report detection delay, false alarms per operating hour, and known failure modes. An anomaly score is not a diagnosis.
