# 03 — Cloud & Cyber Infrastructure

## Scope
Linux operations, networking, containers, deployment, infrastructure as code, distributed systems, observability, application security, and incident response.

## Reference resources
- [Docker getting started](https://docs.docker.com/get-started/)
- [Kubernetes tutorials](https://kubernetes.io/docs/tutorials/)
- [Terraform tutorials](https://developer.hashicorp.com/terraform/tutorials)
- [GitHub Actions documentation](https://docs.github.com/en/actions)
- [Nginx documentation](https://nginx.org/en/docs/)
- [Prometheus overview](https://prometheus.io/docs/introduction/overview/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [PortSwigger Web Security Academy](https://portswigger.net/web-security)
- [Wazuh documentation](https://documentation.wazuh.com/)
- [System Design Primer](https://github.com/donnemartin/system-design-primer)

## Practice resources
- Use the existing Linux mini-PC as a controlled deployment lab.
- [OverTheWire](https://overthewire.org/wargames/) for command-line security practice.
- [Killercoda](https://killercoda.com/) for container and Kubernetes scenarios.
- [Docker labs](https://docs.docker.com/get-started/workshop/)

## Case exercises
1. Deploy a containerized API behind a reverse proxy with TLS.
2. Add CI checks, automated deployment, health checks, and rollback notes.
3. Centralize application logs and expose service metrics.
4. Test backup restoration, not just backup creation.
5. Run an authorized security review using OWASP guidance and document remediation.

## Operational baseline
Use least privilege, secret management, patching, network segmentation where appropriate, tested backups, and monitoring. Never scan or test systems without authorization.

## Books when needed
- *Designing Data-Intensive Applications* — Martin Kleppmann.
- *Site Reliability Engineering* — Google.
- *Computer Networking: A Top-Down Approach* — Kurose and Ross.
