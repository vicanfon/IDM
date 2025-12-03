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
# Removing previous DS2 images from docker.
##########################################################

echo "Removing from docker the current DS2 images.";

IMD_APP=ds2/idm-app:$DS2_VERSION
if docker image inspect $IMD_APP >/dev/null 2>&1; then
    echo "Image exists locally"
    docker rmi $IMD_APP
else
    echo "Image '$IMD_APP' does not exist locally";
fi

IMD_REST=ds2/idm-rest:$DS2_VERSION
if docker image inspect $IMD_REST >/dev/null 2>&1; then
    echo "Image exists locally"
    docker rmi $IMD_REST
else
    echo "Image '$IMD_REST' does not exist locally";
fi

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
# Removing previous DS2 images from docker.
##########################################################

echo "Removing from docker the current DS2 images.";

echo "Removing APP images.";
IMD_APP=ds2/idm-app:$DS2_VERSION
if docker image inspect $IMD_APP >/dev/null 2>&1; then
    echo "Image exists locally"
    docker rmi $IMD_APP
else
    echo "Image '$IMD_APP' does not exist locally";
fi

GITHUB_IMD_APP=ghcr.io/ds2-eu/ds2charts/idm-app:$DS2_VERSION
if docker image inspect $GITHUB_IMD_APP >/dev/null 2>&1; then
    echo "Image exists locally"
    docker rmi $GITHUB_IMD_APP
else
    echo "Image '$GITHUB_IMD_APP' does not exist locally";
fi

echo "Removing REST images.";
IMD_REST=ds2/idm-rest:$DS2_VERSION
if docker image inspect $IMD_REST >/dev/null 2>&1; then
    echo "Image exists locally"
    docker rmi $IMD_REST
else
    echo "Image '$IMD_REST' does not exist locally";
fi

GITHUB_IMD_REST=ghcr.io/ds2-eu/ds2charts/idm-rest:$DS2_VERSION
if docker image inspect $GITHUB_IMD_REST >/dev/null 2>&1; then
    echo "Image exists locally"
    docker rmi $GITHUB_IMD_REST
else
    echo "Image '$GITHUB_IMD_REST' does not exist locally";
fi


echo "Removing MONGO images.";
IDM_MONGO=ds2/idm-mongo:$DS2_VERSION
if docker image inspect $IDM_MONGO >/dev/null 2>&1; then
    echo "Image exists locally"
    docker rmi $IDM_MONGO
else
    echo "Image '$IDM_MONGO' does not exist locally";
fi

GITHUB_IMD_MONGO=ghcr.io/ds2-eu/ds2charts/idm-mongo:$DS2_VERSION
if docker image inspect $GITHUB_IMD_MONGO >/dev/null 2>&1; then
    echo "Image exists locally"
    docker rmi $GITHUB_IMD_MONGO
else
    echo "Image '$GITHUB_IMD_MONGO' does not exist locally";
fi


echo "Removing MINIO images.";
IDM_MINIO=ds2/idm-minio:$DS2_VERSION
if docker image inspect $IDM_MINIO >/dev/null 2>&1; then
    echo "Image exists locally"
    docker rmi $IDM_MINIO
else
    echo "Image '$IDM_MINIO' does not exist locally";
fi

GITHUB_IMD_MINIO=ghcr.io/ds2-eu/ds2charts/idm-minio:$DS2_VERSION
if docker image inspect $GITHUB_IMD_MINIO >/dev/null 2>&1; then
    echo "Image exists locally"
    docker rmi $GITHUB_IMD_MINIO
else
    echo "Image '$GITHUB_IMD_MINIO' does not exist locally";
fi

wait
