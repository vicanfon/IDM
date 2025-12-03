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

echo "Stopping IDM Services..."
bash di-stop-local.sh
wait

cd ..
##########################################################
# Start EDC Indentiy HUB
##########################################################

cd identityhub

echo "Stopping Identityhub..."

bash di-stop-identity.sh
wait 
