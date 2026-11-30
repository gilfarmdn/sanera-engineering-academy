# Smart Agriculture Node

## Goal
Build a field telemetry node for a bounded crop/plot use case.

## MVP
Collect soil moisture and ambient temperature/humidity; transmit readings; visualize trends; issue configurable advisory alerts.

## Milestones
1. Validate the agronomic question with a farmer/field operator.
2. Simulate sensors and define calibration metadata.
3. Implement ESP32 firmware and MQTT telemetry.
4. Add offline buffering and device health status.
5. Add rule-based irrigation advisory with human confirmation.
6. Conduct a supervised field pilot and record sensor maintenance.

## Acceptance
Document calibration, placement, data gaps, alert precision, and user feedback. Do not claim water savings without a measured field trial.

## Safety
Pump/valve actuation needs electrical protection, manual override, dry-run protection, and safe failure behavior. Prototype with low-voltage simulation first.
