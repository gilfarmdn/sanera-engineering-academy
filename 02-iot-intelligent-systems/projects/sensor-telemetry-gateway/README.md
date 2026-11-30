# Sensor Telemetry Gateway

## Goal
Receive messages from simulated or physical devices, validate payloads, and persist readings.

## Architecture
Device/simulator → MQTT broker → ingestion worker → PostgreSQL → dashboard/API.

## Milestones
1. Define JSON schema, units, timestamp semantics, and topic naming.
2. Simulate multiple devices and publish messages.
3. Validate schema and reject malformed/out-of-range values.
4. Persist idempotently using device ID + message ID.
5. Add health metrics, reconnect handling, and replay tests.

## Acceptance
Duplicate messages do not duplicate records; invalid messages are observable; broker restart does not silently stop ingestion.

## Stack
Wokwi or Python simulator, ESP32/ESP-IDF, MQTT, Python, PostgreSQL, Docker.
