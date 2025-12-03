#!/bin/bash

# Stops execution if there is an error.
set -e
# Validates that variables are defined before being used. 
set -u
# Prevents errors in a pipeline from being masked
set -o pipefail

##########################################################
# Start IDM 
##########################################################

cd idm 

echo "Starting IDM Services..."
bash di-start-local.sh

wait

cd ..
##########################################################
# Start EDC Indentiy HUB
##########################################################

cd identityhub

bash di-start-identity.sh
wait 
