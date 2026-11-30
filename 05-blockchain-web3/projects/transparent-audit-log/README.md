# Transparent Audit Log

## Goal
Prototype an append-only event log with independently checkable entries.

## MVP
Register event hashes and timestamps on a local chain; keep detailed records off-chain behind access controls.

## Milestones
Define canonical event schema; hash payloads; register digest and emit event; build verifier; evaluate throughput, cost, and privacy.

## Acceptance
Distinguish tamper-evidence from truth: a ledger can preserve a submitted claim but cannot prove the original event was accurate.