# Troubleshooting and Incident Recovery

Author: Tariq Hussain

## Fault 1: Missing kubelet configuration

Symptom: ops-worker2 NotReady.

Diagnosis: kubelet service skipped startup because
/var/lib/kubelet/config.yaml was missing.

Repair: Restore the original configuration from its
backup and restart kubelet.

Verification: Node Ready and Redis workload recovered.

## Fault 2: Invalid image tag

Symptom: Reports pods entered ImagePullBackOff.

Diagnosis: nginx:1.27-alpne was an invalid image tag.

Repair: Set image to nginx:1.27-alpine.

Verification: Both reporting replicas available.

## Fault 3: Incorrect Service selector

Symptom: Reports Service had no valid endpoints.

Repair: Set selector app=reports.

Verification: Two endpoints and successful HTTP response.

## Fault 4: Excessive memory request

Symptom: Worker pod remained Pending.

Diagnosis: Scheduler reported insufficient memory.

Repair: Set CPU request to 50m, memory request to 64Mi
and memory limit to 128Mi.

Verification: Worker deployment available.

## Fault 5: Invalid application mode

Symptom: CrashLoopBackOff.

Repair: Set APP_MODE=prod.

Verification: Application logs reported running in mode prod.

## Additional Engineering Incidents

### Container image import failure

The standard kind image-loading operation failed with
a missing content digest.

Direct image pulling inside the kind nodes also failed
because the inherited proxy was inaccessible there.

Resolution: Export platform-specific Docker archives
and import them into each node's containerd image store.

### Maintenance scheduling constraints

The initial node drain was blocked by the API
PodDisruptionBudget and restricted scheduling capacity.

Resolution: Temporarily remove the dedicated data-node
taint, complete the controlled drain, uncordon the
general worker and restore the intended workload placement.

### Post-restore API connectivity

Following etcd restoration, reported API pod readiness
did not correspond to working HTTP connectivity.

Resolution: Perform a controlled API deployment rolling
restart and verify authorized frontend connectivity.

### Stale etcd mirror pod

The etcd mirror object reported Pending even though
the actual container was Running and etcd was healthy.

Resolution: Verify the static mirror annotation, delete
only the API mirror object and allow kubelet to recreate it.

The original etcd container ID was preserved.

Final result: All four control-plane components Ready
and all 28 laboratory validation checks passed again.
