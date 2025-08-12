#!/bin/bash

set -eou pipefail
set -x

echo "$1"
SERVICE=$1

start=$SECONDS

cd devops/kubernetes/deployments
TAG_TO_DEPLOY="${CI_COMMIT_SHA}"

function displayDuration {
  duration=$(( SECONDS - start )) && echo "[DURATION] ${duration}"
  start=$SECONDS
}

displayDuration

if [ -e "${SERVICE}-deployment.yaml" ]; then
  sed 's/${CI_COMMIT_SHA}/'${TAG_TO_DEPLOY}'/g' "${SERVICE}-deployment.yaml" > deployment.yaml
  echo "##############################"
  cat deployment.yaml
  echo "##############################"
  echo "SERVICE \"$SERVICE\" deploying."
  kubectl apply -f deployment.yaml
  rm deployment.yaml
fi

displayDuration
