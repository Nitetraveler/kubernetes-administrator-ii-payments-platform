#!/usr/bin/env bash
set -euo pipefail

docker exec \
    -e ETCDCTL_API=3 \
    -e ETCDCTL_ENDPOINTS=https://127.0.0.1:2379 \
    -e ETCDCTL_CACERT=/etc/kubernetes/pki/etcd/ca.crt \
    -e ETCDCTL_CERT=/etc/kubernetes/pki/etcd/server.crt \
    -e ETCDCTL_KEY=/etc/kubernetes/pki/etcd/server.key \
    ops-control-plane etcdctl "$@"
