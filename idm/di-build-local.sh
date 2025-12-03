#!/bin/bash

# Stops execution if there is an error.
set -e
# Validates that variables are defined before being used. 
set -u
# Prevents errors in a pipeline from being masked
set -o pipefail

source .env

# Build the ds2-idm-app image
echo "Building the ds2-idm-app image..."
cd ./idm-app

bash build-prod.sh

echo "Waiting for the process to finish..."
wait

cd ..

# Build the ds2-idm-app image
echo "Building the ds2-idm-rest image..."
cd ./idm-rest

bash build-prod.sh

echo "Waiting for the process to finish..."
wait

cd ..

# Build the ds2-idm-mongo image
echo "Building the ds2-idm-mongo image..."
cd ./idm-database

bash build-prod.sh

echo "Waiting for the process to finish..."
wait

cd ..

# Build the ds2-idm-minio image
echo "Building the ds2-idm-minio image..."
cd ./idm-minio

bash build-prod.sh

echo "Waiting for the process to finish..."
wait

cd ..
