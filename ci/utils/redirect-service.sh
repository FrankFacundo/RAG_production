#!/bin/bash

set -eou pipefail

set -x

SERVICE=$1
CLUSTER=$2
PROJECT=$3

start=$SECONDS

function displayDuration {
  duration=$(( SECONDS - start )) && echo "[DURATION] ${duration}"
  start=$SECONDS
}

cd devops/kubernetes/services
IMAGE="gcr.io/${CONTAINER_REGISTRY_PROJECT}/${SERVICE}"

# We deploy the image corresponding to tag
TAG_TO_DEPLOY="${CI_COMMIT_SHA}"

displayDuration

ALL_IMAGES_PATH="/tmp/images.txt"
gcloud container images list-tags ${IMAGE} > /tmp/images.txt
countOfCommitSha=`echo "0" | grep -i -c "CI_COMMIT_SHA" ${SERVICE}-service.yaml || true`
[ "$countOfCommitSha" = "0" ] && shouldDeployInAnyCase=true || shouldDeployInAnyCase=false
if ! ${shouldDeployInAnyCase} && ! grep -q ${TAG_TO_DEPLOY} /tmp/images.txt ; then
  echo "No service of ${SERVICE} to redirect for ${TAG_TO_DEPLOY}"
  exit 0
fi

displayDuration

if [ -e "${SERVICE}-service.yaml" ] && kubectl get deploy ${SERVICE}-${TAG_TO_DEPLOY} | grep -q ${TAG_TO_DEPLOY}; then
  sed 's/${CI_COMMIT_SHA}/'${TAG_TO_DEPLOY}'/g' "${SERVICE}-service.yaml" \
    > service.yaml
  echo "##############################"
  cat service.yaml
  echo "##############################"
  kubectl apply -f service.yaml
  rm service.yaml
fi
echo "Done deploying \"${SERVICE}\" (on project \"${PROJECT}\")"
echo ""

displayDuration

cd ../../../stacks

echo "Beginning to deploy ingress (on cluster \"${CLUSTER}\" / project \"${PROJECT}\")"
kubectl apply -f ingress.trainingdev1.ai.yaml
echo "Done deploying ingress"
echo ""

displayDuration

if kubectl get deploy -l app=${SERVICE},commit=${TAG_TO_DEPLOY} | grep -q ${TAG_TO_DEPLOY}; then
  echo "Deleting old deployments for \"${SERVICE}\""
  kubectl delete deploy -l app=${SERVICE},commit!=${TAG_TO_DEPLOY}
  echo ""
fi

displayDuration

if kubectl get rs -l app=${SERVICE},commit=${TAG_TO_DEPLOY} | grep -q ${TAG_TO_DEPLOY}; then
  echo "Deleting old replicaset for \"${SERVICE}\""
  kubectl delete rs -l app=${SERVICE},commit!=${TAG_TO_DEPLOY}
  echo ""
fi 

displayDuration