# Kubernetes Administrator II
## Operating a Multi-Node Cluster for a Payments Platform

**Author: Tariq Hussain**  
**Laboratory ID: 79_Kubernetes_Administrator_II**  
**Completion date: December 7, 2026**

![Tasks](https://img.shields.io/badge/Tasks-8%2F8-brightgreen)
![Validation](https://img.shields.io/badge/Validation-28%2F28-brightgreen)
![Challenge](https://img.shields.io/badge/Challenge-PASS-brightgreen)
![Nodes](https://img.shields.io/badge/Nodes-3%2F3-brightgreen)
![Graphics](https://img.shields.io/badge/Graphics-30-blue)
![Kubernetes](https://img.shields.io/badge/Kubernetes-v1.31.0-326CE5)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04_LTS-E95420)

## Executive Summary

This project demonstrates practical Kubernetes administration
for a simulated payments platform using a three-node kind
cluster on Ubuntu 24.04 LTS.

All eight main laboratory tasks were completed, all 28
validation checks passed, and the automated etcd backup
challenge was successfully verified through both manual
and scheduled execution.

The project includes deployment manifests, operational
scripts, execution evidence, technical documentation,
structured analytics and 30 engineering portfolio graphics.

![Executive Summary](portfolio/analytics/30-executive-summary.png)

## Final Acceptance

| Engineering objective | Verified result |
|---|---|
| Main laboratory tasks | 8/8 |
| Original validation checks | 28/28 |
| Failed validation checks | 0 |
| Kubernetes nodes | 3/3 Ready |
| Control-plane components | 4/4 Ready |
| Application pods | 13/13 Running and Ready |
| Current application pod restarts | 0 |
| Troubleshooting faults | 5/5 repaired |
| Persistent volume claims | 2/2 Bound |
| Persistent storage capacity | 400 MiB |
| Network policies | 6 |
| Manual backup job | PASS |
| Scheduled backup job | PASS |
| Observed backup duration | 3 seconds |
| Backup schedule | Every five minutes |
| Off-node snapshot checksums | PASS |
| Portfolio graphics | 30/30 |
| Technical acceptance | PASS |

## Technology Stack

| Technology | Version |
|---|---|
| Host operating system | Ubuntu 24.04 LTS |
| Kubernetes | v1.31.0 |
| kind | v0.24.0 |
| Docker | 29.9.0 |
| containerd | 1.7.18 |
| etcdctl / etcdutl | v3.5.15 |
| nginx | 1.27-alpine |
| Redis | 7.2-alpine |
| BusyBox | 1.36 |
| Metrics Server | v0.7.2 |
| Python | 3.12 |
| Matplotlib | 3.11.2 |

## Cluster Architecture

![Cluster Topology](portfolio/architecture/01-cluster-topology.png)

The cluster consists of:

- ops-control-plane: Kubernetes control plane and etcd.
- ops-worker: General application workloads.
- ops-worker2: Dedicated Redis data workload.

The payments namespace contains the API deployment,
Redis cache, ledger StatefulSet and network-policy clients.

The ops-debug namespace contains the repaired reporting,
worker and application-mode troubleshooting deployments.

## Laboratory Tasks

### Task 1 — Multi-Node Cluster Administration

- Three-node kind cluster.
- Control-plane static pod inspection.
- Kubernetes certificate inspection.
- Static pod creation and mirror pod reconciliation.
- Offline container image import and validation.

### Task 2 — Authentication and RBAC

- Dana client certificate authentication.
- Dedicated kubeconfig context.
- Namespace Role and RoleBinding.
- Group-based ClusterRole and ClusterRoleBinding.
- Restricted CI service account.
- Positive and negative authorization tests.

![RBAC](portfolio/security/06-rbac-matrix.png)

### Task 3 — Resource Governance and Scheduling

- LimitRange default resource configuration.
- ResourceQuota enforcement.
- Node labels and dedicated data-node taint.
- Redis toleration and required node affinity.
- Quota rejection and controlled scale recovery.

![Quota](portfolio/governance/10-resource-quota.png)

### Task 4 — Persistent Storage

- Retain StorageClass.
- Two-replica ledger StatefulSet.
- Persistent volume claim templates.
- Journal persistence across pod recreation.
- Scratch-volume reclaim lifecycle.

![Storage](portfolio/storage/14-persistent-volume-capacity.png)

### Task 5 — Network Security

- ClusterIP and NodePort service testing.
- Default-deny ingress and egress policies.
- Explicit DNS authorization.
- Frontend-to-API authorization.
- Restricted Redis access.
- Positive and negative connectivity tests.

![Network Policies](portfolio/networking/19-connectivity-matrix.png)

### Task 6 — Node Maintenance

- PodDisruptionBudget with minAvailable=2.
- Controlled drain and eviction testing.
- Diagnosis of scheduling constraints.
- Temporary data-node taint removal.
- Node uncordoning and workload recovery.
- Ledger transaction preservation.

### Task 7 — etcd Disaster Recovery

- TLS-authenticated etcd snapshot.
- Off-node backup and checksum verification.
- Simulated application and ConfigMap deletion.
- Offline snapshot restoration.
- Restored etcd data directory.
- Point-in-time state recovery.
- Application and control-plane reconciliation.

![Disaster Recovery](portfolio/recovery/22-etcd-disaster-recovery.png)

### Task 8 — Troubleshooting and Observability

Five deliberately injected faults were diagnosed and repaired:

1. Missing kubelet configuration.
2. Invalid container image tag.
3. Incorrect Service selector.
4. Excessive memory request.
5. Invalid application environment variable.

Metrics Server was deployed and verified using live
node and application resource measurements.

![Troubleshooting](portfolio/recovery/25-five-fault-recovery.png)

## Challenge — Automated etcd Backups

A Kubernetes CronJob creates an etcd snapshot every
five minutes using TLS-authenticated etcdctl.

Implemented controls include:

- Control-plane node selection.
- Required toleration.
- Read-only certificate mount.
- Host-network connectivity.
- Forbidden concurrent execution.
- Restricted backup directory.
- Disabled unnecessary service-account token mounting.
- Manual and scheduled job verification.
- Off-node snapshot copy and checksum validation.

The remote MinIO replication extension is documented
as a proposed production architecture, not a deployed
or tested remote storage service.

![Backup Performance](portfolio/recovery/24-automated-backup-performance.png)

## Observability

![CPU Consumption](portfolio/analytics/26-node-cpu-consumption.png)

![Memory Consumption](portfolio/analytics/27-node-memory-consumption.png)

The performance graphics represent point-in-time
measurements from the actual laboratory environment.
They are not production capacity benchmarks.

## Validation

The laboratory validator is retained as validate-lab.sh.

Recorded result:

    PASSED: 28   FAILED: 0

![Validation](portfolio/analytics/29-validation-results.png)

See evidence/final-original-validation.log and
evidence/final-etcd-reconciliation.log.

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Operations and reproduction](docs/OPERATIONS.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Backup strategy](docs/BACKUP-STRATEGY.md)
- [Final acceptance](docs/FINAL-ACCEPTANCE.md)
- [Security considerations](docs/SECURITY.md)
- [Engineering portfolio](portfolio/INDEX.md)

## Repository Structure

    manifests/          Kubernetes resource definitions
    users/              Non-secret identity configuration
    tools/              Operational and graphics scripts
    evidence/           Execution and validation evidence
    evidence/analytics/ Structured engineering measurements
    portfolio/          Thirty engineering graphics
    docs/               Technical documentation
    kind-ops.yaml       Three-node cluster configuration
    lab.sh              Laboratory environment helper
    break-cluster.sh    Deliberate fault injection
    validate-lab.sh     Laboratory validation script

## Security

Raw etcd snapshots, private keys, client certificates,
kubeconfig files and authentication tokens are excluded
from this repository.

The laboratory uses local kind networking and
lab-specific TLS accommodations. Production deployments
require additional security controls.

## Author

**Tariq Hussain**

Kubernetes Administration | DevOps | AIOps |
Cloud Infrastructure | Security | Disaster Recovery

Completed December 7, 2026.
