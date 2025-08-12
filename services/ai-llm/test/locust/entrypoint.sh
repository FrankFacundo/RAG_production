#!/bin/bash

if [[ "$1" == 'web' ]]; then
    
    locust -f locustfile.py WebsiteUser

elif [[ "$1" == 'cli' ]]; then

    host="localhost:30209"
    locustfile="locustfile.py"

    timestamp=$(date +"%Y-%m-%d_%H-%M-%S")
    users=30
    spawn_rate=1
    run_time="3m"
    html_file="results_${users}users_${spawn_rate}step_${run_time}_${timestamp}.html"
    locust --headless \
        --locustfile ${locustfile} \
        --host ${host} \
        --users ${users} \
        --spawn-rate ${spawn_rate} \
        --run-time ${run_time} \
        --html ${html_file}

fi
