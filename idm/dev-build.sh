#!/bin/bash

# Stops execution if there is an error.
set -e
# Validates that variables are defined before being used. 
set -u
# Prevents errors in a pipeline from being masked
set -o pipefail

source .env

# Build the ds2-datashare-app image.
#echo "Building the ds2-datashare-app image..."
#cd ./datashare-app

#bash dev-build.sh

#cd ..
 
# Build the ds2-idm-app image
echo "Building the ds2-idm-app image..."
cd ./idm-app

bash dev-build.sh

cd ..

# Build the ds2-idm-app image
echo "Building the ds2-idm-rest image..."
cd ./idm-rest

bash dev-build.sh

cd ..

echo "Waiting for the process to finish..."

wait
