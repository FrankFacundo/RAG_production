#!/bin/bash

set -eou pipefail
set -x

DOCKER=$1

if [ ! -f "services/$DOCKER/Dockerfile" ]
then
  echo "no build"
  exit 0
fi

cd services/${DOCKER}

echo "Docker \"$DOCKER\" built normally"
docker build -t ${DOCKER} . --network="host" | while read line ; do echo "$(date)| $line"; done;
docker tag ${DOCKER} gcr.io/${CONTAINER_REGISTRY_PROJECT}/${DOCKER}:${CI_COMMIT_SHA}
docker push gcr.io/${CONTAINER_REGISTRY_PROJECT}/${DOCKER}:${CI_COMMIT_SHA}
echo "pushed gcr.io/${CONTAINER_REGISTRY_PROJECT}/${DOCKER}:${CI_COMMIT_SHA}"
