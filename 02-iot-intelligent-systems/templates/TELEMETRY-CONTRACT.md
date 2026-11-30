# Telemetry Contract

## Topic
Example: `site/{site_id}/device/{device_id}/telemetry`

## Payload schema
```json
{
  "message_id": "uuid",
  "device_id": "device-001",
  "observed_at": "2026-01-01T10:00:00Z",
  "firmware_version": "0.1.0",
  "measurements": {
    "temperature_c": 28.4,
    "soil_moisture_pct": 41.2
  }
}
```

## Semantics
Define units, valid ranges, timestamp source, missing-value representation, message ordering, and duplicate handling.

## Delivery
QoS, retained-message policy, expiry, retry, and offline buffering.

## Security
Authentication, authorization, TLS, topic ACL, and credential rotation.
