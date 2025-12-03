#!/bin/bash

# Stops execution if there is an error.
set -e
# Validates that variables are defined before being used. 
set -u
# Prevents errors in a pipeline from being masked
set -o pipefail

##########################################################
# Stop DSS
##########################################################

echo "Stop Identity containers using compose file.";
bash di-stop-identity.sh
wait

echo "Rebuild the Identit images.";
bash di-build-identity-images.sh
wait

echo "Starting Identity containers using compose file.";
#bash start-identity.sh
docker-compose -f docker-compose.yml up -d
wait
