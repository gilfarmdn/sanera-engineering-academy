# Security Baseline Automation

## Goal
Create a repeatable security checklist and automated checks for a small Linux-hosted application.

## MVP
Dependency scanning, secret scanning, container image scanning, secure headers, least-privilege service account, firewall review, and backup checks.

## Milestones
1. Threat-model the application.
2. Add static/dependency checks in CI.
3. Harden container and host configuration.
4. Verify secrets are externalized.
5. Produce a machine-readable findings report.
6. Retest fixes and record exceptions.

## Acceptance
Findings are reproducible, prioritized by impact, and mapped to remediation. No intrusive testing outside authorized systems.
