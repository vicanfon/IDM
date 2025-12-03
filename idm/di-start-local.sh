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

docker-compose -f local-docker-compose.yml down
wait

##########################################################
# Removing previous DS2 images from docker.
##########################################################

echo "Removing from docker the current DS2 images.";

bash di-remove-images.sh

wait

##########################################################
# Building NEW images.
##########################################################

echo "Building NEW images..."

bash di-build-prod.sh

echo "Waiting for the rebuild process to finish..."

wait

##########################################################
# Start DSS
##########################################################
docker-compose -f local-docker-compose.yml up -d

wait
