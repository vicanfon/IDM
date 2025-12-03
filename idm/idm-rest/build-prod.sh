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

#docker build -f DockerfileProd -t ds2/ds2idm-rest:0.4.0 .
docker build -f Dockerfile -t ds2/idm-rest:$DS2_VERSION .

docker tag ds2/idm-rest:$DS2_VERSION ghcr.io/ds2-eu/ds2charts/idm-rest:$DS2_VERSION
