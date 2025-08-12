#!/bin/bash

set -x

if [[ "$1" == 'run' ]];then

    pushd generators
    ./entrypoint.sh dev
    popd

    pushd devops/docker-compose
    docker compose up --build
    popd

fi

if [[ "$1" == 'stop' ]];then

    pushd devops/docker-compose
    docker compose stop
    popd

fi

if [[ "$1" == 'clean' ]];then

    pushd generators
    ./entrypoint.sh clean
    popd

fi
