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

echo "Stopping Identityhub containers...";

# docker-compose -f docker-compose-identityhub.yml down
# wait
# 
# docker-compose -f docker-compose-issuer.yml down
# wait
# 
# docker-compose -f docker-compose-postgres.yml down
# wait

docker-compose -f docker-compose.yml down
wait
