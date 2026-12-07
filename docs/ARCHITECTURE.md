# Kubernetes Architecture

Author: Tariq Hussain

## Infrastructure

The laboratory uses a three-node kind cluster on Ubuntu
24.04 LTS with Kubernetes v1.31.0.

## Logical Topology

    Ubuntu Host
    |
    +-- Docker / kind
        |
        +-- ops-control-plane
        |   +-- kube-apiserver
        |   +-- kube-controller-manager
        |   +-- kube-scheduler
        |   +-- etcd
        |   +-- etcd backup jobs
        |
        +-- ops-worker
        |   +-- Payments API
        |   +-- Ledger StatefulSet
        |   +-- Network-policy clients
        |   +-- Troubleshooting workloads
        |
        +-- ops-worker2
            +-- Redis cache

## Governance

The payments namespace uses ResourceQuota and LimitRange
to restrict aggregate resource consumption and provide
default container resource settings.

Redis is scheduled onto the dedicated data node using
required node affinity and a matching toleration.

## Storage

The ledger StatefulSet has two persistent claims of
200 MiB each, using the retain-local StorageClass.

The local volumes are node-dependent. Node availability
and volume affinity must be considered during maintenance.

## Networking

Six NetworkPolicies implement default-deny behavior
with explicit DNS, API and Redis connectivity exceptions.

## Availability

The API deployment maintains three replicas and a
PodDisruptionBudget requiring two available replicas.

The single control-plane architecture is appropriate
for this laboratory but is not a highly available
production control plane.

## Observability

Metrics Server provides live CPU and memory measurements.
The captured analytics are retained under evidence/analytics.

## Recovery

The etcd database was restored from a verified snapshot.
Both application state and control-plane mirror metadata
were subsequently reconciled.
