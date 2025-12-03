from datetime import datetime

from bson.objectid import ObjectId
from typing import List, Optional
from fastapi import APIRouter, Body

from ..components import MongoDataAccess
from ..components.GenerateCredentials import GenerateCredentials

from ..utils.Constants import MongoCollections, MembershipRequestStatus, MembershipRequestQuery, DataspaceValidationMethods
from ..utils.Utils import raise_html_exception, fastapi_encode

from ..models.RequestModels import MembershipRequestUIModel, MembershipResponseUIModel

COLLECTION_NAME = MongoCollections.MEMBERSHIP_REQUEST.value
print("COLLECTION_NAME - ", COLLECTION_NAME)

router = APIRouter(
    prefix="/idm-api/membership-request",
    tags=["membership-request"],
    # dependencies=[Depends(get_token_header)],
    responses={404: {"description": "Not found"}}
)


@router.get("/")
#def test_auth(id_token: KeycloakIDToken=Security(auth.required)):
def test_auth(): 
   return dict(message=f"Membership Request- Hello world!!")


@router.get("/get/{entity_id}")
async def get_entity(entity_id: str):
    
    coll = None
    
    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        print(entity_id)
        found = coll.find_one({"_id": ObjectId(entity_id)})
        # print(found)
        if found:
            found["id"] = str(found["_id"])
            del found["_id"]
        
        return found

    except Exception as ex:
        raise_html_exception(ex)
    
    finally:
        MongoDataAccess.close_connection(coll)


@router.get("/find")
async def find_entities():
    # access_token: str = Depends(get_lazy_token)):
    result: List[dict]
    result = list()

    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        # print(mfg_model)
        found = coll.find()
    
        # print(found)
        for preset in found:
            preset["id"] = str(preset["_id"])
            del preset["_id"]
            result.append(preset)
    
        MongoDataAccess.close_connection(coll)

        return result
    except Exception as ex:
        raise_html_exception(ex)


@router.get("/list/{type_id}/{entity_id}/{status}")
async def list_entities(type_id: str, entity_id: str, status: Optional[str]):  # , access_token: str = Depends(get_lazy_token)):
    
    result: List[dict]
    result = list()
    
    match_query = dict()
    if type_id == MembershipRequestQuery.ORGANIZATION.value:
        match_query["$match"] = { "organizationId": ObjectId(entity_id) } # Filter by organization}
    elif type_id == MembershipRequestQuery.DATASPACE.value:
        match_query["$match"] = { "dataspaceId": ObjectId(entity_id) } # Filter by organization
    elif type_id == MembershipRequestQuery.USER.value:
        match_query["$match"] = { "requestedBy": entity_id } # Filter by organization
    else:
        raise_html_exception("Invalid ID type")

    if status and status != "ALL":
        match_query["$match"]["status"] = status

    try: 
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        # Perform the $lookup aggregation
        pipeline = [
            {
                "$addFields": {
                    #"dataspaceId": { "$convert": { "input": "$dataspaceId", "to": "objectId" } }
                    "dataspaceId": {
                        "$cond": {
                            "if": { "$regexMatch": { "input": "$dataspaceId", "regex": "^[a-fA-F0-9]{24}$" } },
                            "then": { "$toObjectId": "$dataspaceId" },
                            "else": None  # Keep invalid IDs as `None`
                        }
                    },
                    "organizationId": {
                        "$cond": {
                            "if": { "$regexMatch": { "input": "$organizationId", "regex": "^[a-fA-F0-9]{24}$" } },
                            "then": { "$toObjectId": "$organizationId" },
                            "else": None  # Keep invalid IDs as `None`
                        }
                    }
                }
            },
            {
                "$lookup": {
                    "from": MongoCollections.DATASPACES.value,  # Collection to join
                    "localField": "dataspaceId",  # Converted field
                    "foreignField": "_id",  # Matching field in customers collection
                    "as": "dataspace",  # Output alias
                }
            },
            {
                "$lookup": {
                    "from": MongoCollections.ORGANIZATIONS.value,  # Collection to join
                    "localField": "organizationId",  # Converted field
                    "foreignField": "_id",  # Matching field in customers collection
                    "as": "organization",  # Output alias
                }
            },
            match_query
        ]
        # print (f"Pipeline: {pipeline}")
        # Execute the aggregation
        found  = coll.aggregate(pipeline)

        # print(found)
        for item in found:
            item["id"] = str(item["_id"])
            del item["_id"]
            result.append(item)
    
        MongoDataAccess.close_connection(coll)
    
        return fastapi_encode(result)

    except Exception as ex:
        raise_html_exception(ex)


@router.post("/request")
async def organization_request(entity: MembershipRequestUIModel
                            = Body(..., title="Membership Request model",
                                   description="An Membership Request model.")):
    # , access_token: str = Depends(get_lazy_token)):
    print("organization_request: Begin")
    coll = None
    
    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        mongo_model = entity.model_dump(by_alias=True)
        
        now = datetime.now()
        mongo_model["createdAt"] = now
        mongo_model["updatedAt"] = now
        mongo_model["createdBy"] = entity.requested_by
        mongo_model["updatedBy"] = entity.requested_by
        
        mongo_model["requestedDate"] = now
        mongo_model["status"] = MembershipRequestStatus.REQUESTED.value
        mongo_model["responseBy"] = None
        mongo_model["responseDate"] = None
        
        result_ins = coll.insert_one(mongo_model, True)
        
        result = {
            "acknowledged": result_ins.acknowledged,
            "insertedId": result_ins.inserted_id,
            "insertedAt": now
            }

        return fastapi_encode(result)
    except Exception as ex:
        raise_html_exception(ex)
    finally:
        MongoDataAccess.close_connection(coll)


@router.post("/response")
async def organization_response(entity: MembershipResponseUIModel
                            = Body(..., title="Membership Response model",
                                   description="An Membership Request model.")):
    
    print("organization_response: Begin")
    db = None

    try:
        db = MongoDataAccess.get_db()

        coll = db[COLLECTION_NAME]
        result = dict()

        with db.client.start_session() as session:
            # Start transaction
            with session.start_transaction():

                mongo_model = entity.model_dump(by_alias=True)

                now = datetime.now()
                mongo_model["responseDate"] = now
                mongo_model["updatedBy"] = entity.response_by
                mongo_model["updatedAt"] = now
        
                entity_id = ObjectId(mongo_model["id"])
                del mongo_model["id"]
        
                result_upd = coll.update_one({ "_id": entity_id }, { "$set": mongo_model }, True, session=session)
                print(f"Update Result: {result_upd.raw_result}")

                result = {
                    "acknowledged": result_upd.acknowledged,
                    "matchedCount": result_upd.matched_count,
                    "modifiedCount": result_upd.modified_count,
                    "updatedAt": now
                    }

                if entity.status == MembershipRequestStatus.ACCEPTED.value:
                    mem_req = coll.find_one({ "_id": entity_id })
                    print(f"Find Result: {mem_req}")

                    # Update the organization with validation success.
                    result_link = MongoDataAccess.link_dataspace_organization(db, session, mem_req["dataspaceId"], mem_req["organizationId"], 
                                                            DataspaceValidationMethods.DATASPACE_AUTHORITY.value, 
                                                            entity.response_by, entity.response_by)

                    print(f"Link Organization to Dataspace Result: { result_link }")

                    session.commit_transaction()

                    #print("Here we need to create the DS2 Membership credentials")
                    #print("Also, we need to update the user with the Organization and User Datavase...")
                    cred_obj = GenerateCredentials() 
                    response = await cred_obj.generate_credentials(mem_req["organizationId"], mem_req["dataspaceId"],
                                                                entity.response_by, mem_req["requestedBy"])
                    print("GenerateCredentials - response: ", response)
            
                else:
                    session.commit_transaction()

        return fastapi_encode(result)

    except Exception as ex:
        raise_html_exception(ex)
    
    finally:
        MongoDataAccess.close_db(db)


@router.post("/validated")  # , response_model=List[InputParamModel])
async def membership_validated(entity: dict
                            = Body(..., title="Validated Membership Response",
                                   description="Validated Membership Response.")):

    print("membership_validated: Begin")
    
    db = None

    try:
        db = MongoDataAccess.get_db()
        
        org_coll = db[MongoCollections.ORGANIZATIONS.value]

        organization = org_coll.find_one({ "_id": ObjectId(entity["organizationId"]) })

        # Get Dataspace validation details
        ds = [ dataspace for dataspace in organization["dataspaces"] if dataspace["dataspaceId"] == entity["dataspaceId"] ]

        if ds is not None and len(ds) > 0 and "validated" in ds[0] and ds[0]["validated"] == True:
            # "organizationId": "686c170635c09c7d105f7e35",
            # "requestedBy": this.currentUser["username"],
            # "dataspaceId": this.form.dataspaceId,
            # "responseBy": this.validationMethod + "-authentication"

            coll = db[COLLECTION_NAME]

            now = datetime.now()
            entity["createdAt"] = now
            entity["updatedAt"] = now
            entity["requestedDate"] = now
            entity["responseDate"] = now
            entity["createdBy"] = entity["responseBy"]
            entity["updatedBy"] = entity["responseBy"]
            entity["status"] = MembershipRequestStatus.ACCEPTED.value
        
            result_ins = coll.insert_one(entity)
        
            result = {
                "acknowledged": result_ins.acknowledged,
                "insertedId": result_ins.inserted_id,
                "insertedAt": now
                }

            # print("Here we need to create the DS2 Membership credentials")
            # print("Also, we need to update the user with the Organization and User database...")
            cred_obj = GenerateCredentials() 
            response = await cred_obj.generate_credentials(entity["organizationId"], entity["dataspaceId"],
                                                        entity["responseBy"], entity["requestedBy"])
            print("GenerateCredentials - response: ", response)
        
        else:
            result = {
                "error": True,
                "message": "Organization has not been validated yet."
                }

        return fastapi_encode(result)

    except Exception as ex:
        raise_html_exception(ex)
    
    finally:
        MongoDataAccess.close_db(db)
