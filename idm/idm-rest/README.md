## Python Rest

A basic REST API built using Python FAST API (https://fastapi.tiangolo.com/). 

It is accessed from the Cost Modelling Tool in order to submit and pull data to/from the Mongo DB so it can then do what is required by users in terms of editing the excel samples from relevant users.

## Running it 

./docker-build - builds the docker image that contains the tool. It is just a simple nginx instance with the html running on it

./docker-run - run the docker image, once running (can be confirmed using the docker ps command) you can navigate to localhost:8080 inside your web browser and should see the base 'hello world'. 

Once running you can navigate to: http://localhost:7054/docs#/

And you will see all the available endpoints.

Get /: Returns hello world, base page
Get /input_parameters: Get all input parameters that currently exist in the Mongo DB
Put /input_parameters: put a new document into the mongo DB
Delete /input_parameters: delete all documents in the cost_modelling collection within the mongo db
Post /test: test record insertion to the Mongo DB. Sends a dummy record.
Get /input_parameters{parameter_name}: get a specific parameter and its values from the DB