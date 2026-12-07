# Operations and Reproduction Guide

Author: Tariq Hussain

## Requirements

- Ubuntu Linux host.
- Docker.
- kind v0.24.0.
- kubectl v1.31.0.
- etcdctl and etcdutl v3.5.15.
- curl, jq, OpenSSL and Git.
- Python 3 with virtual environment support.
- Sufficient memory and disk capacity.

The original laboratory was completed on Ubuntu 24.04
with two CPUs, approximately 3.7 GiB RAM and temporary
swap assistance.

## Environment

Install the required binaries and configure the paths
in lab.sh for the local project directory.

Create a new isolated cluster using kind-ops.yaml.

Use the laboratory-specific kubeconfig and confirm the
active Kubernetes context before applying manifests.

## Deployment Sequence

1. Create and verify the three-node cluster.
2. Import required container images.
3. Configure the payments namespace.
4. Generate fresh Dana credentials and configure RBAC.
5. Apply resource governance and node scheduling controls.
6. Deploy the API and Redis cache.
7. Configure persistent ledger storage.
8. Configure Services, test clients and NetworkPolicies.
9. Apply the API PodDisruptionBudget.
10. Perform controlled node maintenance.
11. Create and verify an etcd snapshot.
12. Perform the controlled disaster-recovery exercise.
13. Execute and repair the five troubleshooting faults.
14. Deploy Metrics Server.
15. Deploy and verify the backup CronJob.
16. Execute the laboratory validator.

Apply manifests selectively and in dependency order.
Do not blindly apply the entire manifests directory:
it contains exercise-specific and intermediate resources.

The break-cluster.sh script deliberately disrupts the
laboratory and must never be executed against production.

## Validation

    source lab.sh
    ./validate-lab.sh

The complete validator requires the live laboratory
state, freshly generated credentials and an off-node
snapshot produced during the recovery exercise.

The GitHub repository intentionally excludes credentials
and raw database snapshots.

## Regenerate Portfolio

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements-portfolio.txt
    python tools/generate_portfolio.py

The graphics generator uses the retained structured
analytics and verified laboratory outcomes.

## Integrity Verification

    sha256sum -c evidence/portfolio-SHA256SUMS
    sha256sum -c evidence/SHA256SUMS

## Cleanup

Complete all acceptance checks and preserve required
backups before deleting the kind cluster.

Remove only laboratory-specific runtime resources.
Preserve provider services and unrelated host resources.
