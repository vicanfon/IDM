#!/bin/bash

# Stops execution if there is an error.
set -e
# Validates that variables are defined before being used. 
set -u
# Prevents errors in a pipeline from being masked
set -o pipefail

source .mongo.env

echo "Loading data into MongoDB the Catalogs information"
docker exec mongo mongoimport mongodb://$MONGO_SERVER:$MONGO_PORT/$MONGO_DATABASE --collection Catalogs --file /data/scripts/Catalogs.json --jsonArray
wait

echo "Loading data into MongoDB the ds2_configuration information"
docker exec mongo mongoimport mongodb://$MONGO_SERVER:$MONGO_PORT/$MONGO_DATABASE --collection ds2_configuration --file /data/scripts/ds2_configuration.json --jsonArray
wait

echo "Loading data into MongoDB the Tags information"
docker exec mongo mongoimport mongodb://$MONGO_SERVER:$MONGO_PORT/$MONGO_DATABASE --collection Tags --file /data/scripts/Tags.json --jsonArray
wait
