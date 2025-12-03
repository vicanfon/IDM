from typing import Optional
from bson.objectid import ObjectId
from pymongo.database import Database

from  ..utils.Constants import MongoCollections

def dataspaces_list(db: Database, query: Optional[dict]):
    match_query = dict()
    match_query["$match"] = dict()  # Initialize the $match stage with an empty dictionary
    if query is not None:
        match_query["$match"] = query
    # match_query["$match"]["organizationId"] =  ObjectId(entity_id) # Filter by organization}
    # match_query["$match"]["requestedBy"] = entity_id # Filter by organization
    if "_id" not in match_query["$match"]:
        match_query["$match"]["_id"] = { "$exists": True, "$ne": None }  # Default match condition to ensure _id exists and is not null
    
    add_fields = {
        "$addFields": {
            "dataspaceId": { "$toString": "$_id" },
            }
    }

    lookup = {
        "$lookup": {
            "from": MongoCollections.ORGANIZATIONS.value,  # Collection to join
            "localField": "dataspaceId",  # Converted field
            "foreignField": "dataspaceId",  # Matching field in customers collection
            "as": "organizations",  # Output alias
        }
    }

    members = {
        "$addFields": {
            "members": { "$size": "$organizations" }
        }
    }

    project_results = {
        "$project": {
            "organizations": 0
        }
    }
    pipeline = [
        add_fields,
        lookup,
        members,
        match_query,
        project_results
    ]
    print("pipeline - ", pipeline)
    
    result = list(db[MongoCollections.DATASPACES.value].aggregate(pipeline))

    return result