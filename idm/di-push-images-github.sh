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
# Pushing images to GitHUB.
##########################################################

echo "Pushing IDM APP image to GitHUB..."
docker push ghcr.io/ds2-eu/ds2charts/idm-app:$DS2_VERSION

echo "Pushing IDM REST  image to GitHUB..."
docker push ghcr.io/ds2-eu/ds2charts/idm-rest:$DS2_VERSION

echo "Pushing IDM MONGO image to GitHUB..."
docker push ghcr.io/ds2-eu/ds2charts/idm-mongo:$DS2_VERSION

echo "Pushing IDM MINIO image to GitHUB..."
docker push ghcr.io/ds2-eu/ds2charts/idm-minio:$DS2_VERSION


echo "Waiting for images to be uploaded..."
wait
