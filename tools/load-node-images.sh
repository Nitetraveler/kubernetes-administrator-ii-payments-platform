#!/usr/bin/env bash
set -euo pipefail

NODE="${1:?Node name required}"

for IMAGE in \
    docker.io/library/nginx:1.27-alpine \
    docker.io/library/redis:7.2-alpine \
    docker.io/library/busybox:1.36
do
    echo "[$NODE] Checking $IMAGE"

    if docker exec "$NODE" crictl inspecti "$IMAGE" \
        >/dev/null 2>&1
    then
        echo "[$NODE] Image already available: $IMAGE"
    else
        timeout 180 docker exec "$NODE" crictl pull "$IMAGE"
    fi

    docker exec "$NODE" crictl inspecti "$IMAGE" \
        >/dev/null

    echo "[$NODE] PASS: $IMAGE"
done
