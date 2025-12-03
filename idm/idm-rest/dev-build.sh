#!/bin/bash

# Stops execution if there is an error.
set -e
# Validates that variables are defined before being used. 
set -u
# Prevents errors in a pipeline from being masked
set -o pipefail

source ../.env

if [ -z "$DS2_VERSION" ]; then 
	echo "DS2 VERSION is NOT set."; 
	exit 1;
else 
	echo "DS2 Version is set to '$DS2_VERSION'"; 
fi

#docker build -t ds2/ds2idm-devrest:0.5.0 .
docker build -f DockerfileDev -t ds2/idm-rest-dev:$DS2_VERSION .
