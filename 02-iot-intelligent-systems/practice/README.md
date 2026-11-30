# Practice Lab — IoT & Intelligent Systems

## Simulators and labs
- [Wokwi](https://wokwi.com/)
- [Tinkercad Circuits](https://www.tinkercad.com/circuits)
- [SparkFun Tutorials](https://learn.sparkfun.com/)
- [Adafruit Learning](https://learn.adafruit.com/)

## Lab 01 — Sensor telemetry
Simulate temperature and humidity readings. Define units, timestamps, device ID, and payload schema. Deliver a publisher and sample payload.

## Lab 02 — MQTT pipeline
Publish telemetry to a broker, subscribe from a separate process, and handle reconnects, retained messages, and QoS trade-offs. Deliver a reproducible local broker setup.

## Lab 03 — Device reliability
Simulate intermittent connectivity, duplicate messages, clock drift, and invalid sensor readings. Deliver a failure matrix and resilient ingestion logic.

## Lab 04 — Actuator safety
Model a relay or pump as an actuator. Add safe defaults, command validation, manual override, and a simulated emergency stop. Never test mains-powered hardware without qualified supervision.

## Lab 05 — Edge inference
Run a small classifier or threshold-based detector near the device. Compare latency, memory, and network traffic with server-side inference.

## Lab 06 — Fleet operations
Design device identity, provisioning, credential rotation, OTA update, firmware version reporting, and decommissioning.

## Deliverables
Firmware/simulator source, wiring or simulation diagram, MQTT topic contract, sample telemetry, test log, and security notes.
