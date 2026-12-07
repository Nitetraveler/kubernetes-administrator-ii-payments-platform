# Automated etcd Backup and Disaster Recovery

Author: Tariq Hussain

## Implemented Strategy

- Kubernetes CronJob scheduled every five minutes.
- Concurrent executions forbidden.
- Control-plane node placement enforced.
- TLS-authenticated etcd snapshot operation.
- Read-only certificate mount.
- Snapshot integrity verification with etcdutl.
- Verified manual off-node copy with SHA-256 checksums.

## Why Node-Local Backups Are Insufficient

A control-plane failure, disk corruption, accidental deletion,
or loss of the underlying host could destroy both the live
etcd database and its local snapshots.

Copying a snapshot from the kind node to the Ubuntu host
protects against node-container loss but not host loss.

## Proposed Production Extension

Use an independent MinIO object-storage deployment.

An automated uploader using the open-source MinIO client
would transfer verified snapshots to a remote bucket.

Recommended controls:

- TLS-encrypted transport.
- Least-privilege backup credentials.
- Timestamped and versioned snapshot objects.
- Encryption at rest.
- Object retention and immutability.
- Automated checksum verification.
- Backup failure monitoring.
- Periodic isolated disaster-recovery exercises.

## Recovery Objectives

The five-minute schedule targets an RPO of five minutes
when backups and remote transfers succeed.

RTO must be established through measured recovery drills.

## Security

etcd snapshots can contain Kubernetes Secrets and other
sensitive cluster data. Never publish snapshots, private
keys, credentials or kubeconfig files to GitHub.

## Implementation Scope

The local CronJob and manual off-node copy are implemented
in this laboratory. Remote MinIO replication is a proposed
production extension, not a deployed service.
