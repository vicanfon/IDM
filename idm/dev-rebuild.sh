#!/bin/bash

# Stops execution if there is an error.
set -e
# Validates that variables are defined before being used. 
set -u
# Prevents errors in a pipeline from being masked
set -o pipefail

source .env

if [ -z "$DS2_VERSION" ]; then 
    echo "DS2 VERSION is NOT set."; 
    exit 1;
else 
    echo "DS2 Version is set to '$DS2_VERSION'"; 
fi

##########################################################
# Stop DSS
##########################################################

echo "Stopping DS2 containers using compose file.";

docker-compose -f dev-docker-compose.yml down
wait

##########################################################
# Removing previous DS2 images from docker.
##########################################################

echo "Removing from docker the current DS2 images.";

IMD_APP=ds2/idm-app-dev:$DS2_VERSION
if docker image inspect $IMD_APP >/dev/null 2>&1; then
    echo "Image exists locally"
    docker rmi $IMD_APP
else
    echo "Image '$IMD_APP' does not exist locally";
fi

IMD_REST=DS2/idm-rest-dev:$DS2_VERSION
if docker image inspect $IMD_REST >/dev/null 2>&1; then
    echo "Image exists locally"
    docker rmi $IMD_REST
else
    echo "Image '$IMD_REST' does not exist locally";
fi

#DATA_SHARE=informationcatalyst/datasharedev:$DS2_VERSION
#if docker image inspect $DATA_SHARE >/dev/null 2>&1; then
#    echo "Image exists locally"
#    docker rmi $DATA_SHARE
#else
#    echo "Image '$DATA_SHARE' does not exist locally";
#fi

wait

##########################################################
# Building NEW images.
##########################################################

echo "Building NEW images..."

bash dev-build.sh

echo "Waiting for the rebuild process to finish..."

wait

##########################################################
# Start DSS
##########################################################
docker-compose -f dev-docker-compose.yml up -d

wait
