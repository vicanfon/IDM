#!/bin/bash

# Stops execution if there is an error.
set -e
# Validates that variables are defined before being used. 
set -u
# Prevents errors in a pipeline from being masked
set -o pipefail

##########################################################
# Rebuild Identity image
##########################################################

echo "Rebuild Identity Image..";

echo "Removing current Identity Hub image.";

IMD_IDENTITY=identity-hub:latest
if docker image inspect $IMD_IDENTITY >/dev/null 2>&1; then
    echo "Image exists locally. Removing..."
    docker rmi $IMD_IDENTITY
else
    echo "Image '$IMD_IDENTITY' does not exist locally";
fi

echo "Cleaning previous building...";
./gradlew clean
wait

echo "Building Identity Hub...";
./gradlew :launcher:identityhub:shadowJar
wait

echo "Building docker Images...";
docker build -t identity-hub ./launcher/identityhub
wait

echo "Image has been build";

