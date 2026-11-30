# Self-Hosted Deployment Platform

## Goal
Standardize deployment of small web services to a Linux host.

## MVP
Docker Compose deployment, reverse proxy, TLS, environment configuration, health checks, logs, backup, and rollback instructions.

## Milestones
1. Deploy one sample API and database.
2. Add Nginx routing and TLS.
3. Add CI test/build workflow.
4. Add health checks and resource limits.
5. Document backup/restore and rollback.
6. Add monitoring and host hardening.

## Acceptance
A fresh deployment is reproducible; secrets are not in Git; restore is tested; service failure is visible.
