#!/bin/bash

set -eou pipefail

IFS=$'\n\t'

SERVICE=${1}
DAYS=7
SECONDS_PER_DAY=86400
EXPIRY_DATE=$(date +%Y-%m-%d -d@"$(( `date +%s`- ${DAYS}*${SECONDS_PER_DAY}))")

IMAGE="gcr.io/${CONTAINER_REGISTRY_PROJECT}/${SERVICE}"
for digest in $(gcloud container images list-tags ${IMAGE} --limit=999999 --sort-by=TIMESTAMP \
  --filter="timestamp.datetime < '${EXPIRY_DATE}'" --format='get(digest)'); do
  (
    set -x
    gcloud container images delete -q --force-delete-tags "${IMAGE}@${digest}"
  )
done
