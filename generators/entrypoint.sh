#!/bin/bash

function convert {
    env_file=".env"
    output_script="env.sh"

    > "$output_script"

    while IFS= read -r line; do
        if [[ "$line" =~ .*=.* ]]; then
            echo "export $line" >> "$output_script"
        fi
    done < ${env_file}
}

if [[ "$1" == 'staging' ]]; then

    python3 generate_env.py --environment $1

    cp .env ../ci/utils

fi

if [[ "$1" == 'dev' ]]; then

    python3 generate_env.py --environment $1
    source .env

    SERVICES=(${SERVICES_BACKEND_PY_DIR} ${SERVICES_POSTGRES_DIR})

    for service in "${SERVICES[@]}"; do
        cp .env ../services/$service
    done

    cp .env ../ci/utils
    cp .env ../devops/docker-compose/.env
    convert

fi

if [[ "$1" == 'clean' ]]; then

    SERVICES=(${SERVICES_BACKEND_PY_DIR} ${SERVICES_POSTGRES_DIR})
    for service in "${SERVICES[@]}"; do
        path="../services/$service/.env"
        rm $path
    done

    rm ../ci/utils/.env
    rm .env
    rm env.sh

fi
