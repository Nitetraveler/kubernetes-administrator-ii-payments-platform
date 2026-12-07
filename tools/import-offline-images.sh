#!/usr/bin/env bash
set -euo pipefail

TMPDIR=$(mktemp -d)
trap 'rm -rf -- "$TMPDIR"' EXIT

for IMAGE in \
    nginx:1.27-alpine \
    redis:7.2-alpine \
    busybox:1.36
do
    echo "========== EXPORT $IMAGE =========="

    docker image inspect "$IMAGE" >/dev/null

    ARCHIVE="$TMPDIR/image.tar"

    docker image save \
        --platform=linux/amd64 \
        -o "$ARCHIVE" \
        "$IMAGE"

    ls -lh "$ARCHIVE"

    for NODE in ops-control-plane ops-worker ops-worker2
    do
        echo "========== IMPORT $IMAGE INTO $NODE =========="

        docker exec -i "$NODE" \
            ctr --namespace k8s.io images import \
            --platform linux/amd64 \
            --snapshotter overlayfs \
            - < "$ARCHIVE"

        docker exec "$NODE" crictl inspecti \
            "docker.io/library/$IMAGE" >/dev/null

        echo "PASS: $NODE / $IMAGE"
    done

    rm -f "$ARCHIVE"
done
