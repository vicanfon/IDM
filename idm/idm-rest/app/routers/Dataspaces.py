import os
import random
from re import U

from bson.objectid import ObjectId
from typing import List
from fastapi import APIRouter, Body, Path
from datetime import datetime

from pymongo.results import UpdateResult

from . import Organizations
from ..components import MongoDataAccess, ComplexQuery, GenerateCredentials

from ..utils.Constants import MongoCollections, MembershipRequestStatus
from ..utils.Utils import raise_html_exception, fastapi_encode

LOCAL_DID = os.getenv("LOCAL_DID", "did:web:192.168.50.231%3A7083")
COLLECTION_NAME = MongoCollections.DATASPACES.value
print("COLLECTION_NAME - ", COLLECTION_NAME)

router = APIRouter(
    prefix="/idm-api/dataspaces",
    tags=["dataspace"],
    # dependencies=[Depends(get_token_header)],
    responses={404: {"description": "Not found"}},
)


@router.get("/")
#def test_auth(id_token: KeycloakIDToken=Security(auth.required)):
def test(): 
   return dict(message=f"Dataspace - Hello world!!")


@router.get("/get/{entity_id}")
async def get_entity(entity_id: str):
    
    db = None
    
    try:
        db = MongoDataAccess.get_db()

        coll = db[COLLECTION_NAME]

        print(entity_id)
        dataspace = coll.find_one({"_id": ObjectId(entity_id)})
        # print(found)
        if dataspace:
            # coll_org = db[MongoCollections.ORGANIZATIONS]
            # Count the number of related Companies
            # members_count = coll_org.count_documents({"dataspaceId": entity_id})

            # Add the Members count to the result
            # dataspace["members"] = members_count
            if "memberList" in dataspace:
                    dataspace["members"] = len(dataspace["memberList"])
            else:
                dataspace["members"] = 0
            
            dataspace["id"] = str(dataspace["_id"])
            del dataspace["_id"]
        
        return dataspace

    except Exception as ex:
        raise_html_exception(ex)
    
    finally:
        MongoDataAccess.close_connection(coll)

@router.get("/find")
async def find_entities():
    # access_token: str = Depends(get_lazy_token)):
    result: List[dict]
    
    result = list()
    db = None

    try:
        db = get_db()
        
        found = ComplexQuery.dataspaces_list(db, None)

        for preset in found:
            preset["id"] = str(preset["_id"])
            del preset["_id"]
            result.append(preset)
        
        return result
    except Exception as ex:
        raise_html_exception(ex)
    
    finally:
        close_db(db)


@router.get("/list")
async def list_entities():  # , access_token: str = Depends(get_lazy_token)):
    
    result: List[dict]
    result = list()
    
    try: 
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        # print(mfg_model)
        # found = coll.find({"role": role, "phase": phase})
        found = coll.find()
        print(found)
        for preset in found:
            preset["id"] = str(preset["_id"])
            del preset["_id"]
            result.append(preset)
    
        return result
    except Exception as ex:
        raise_html_exception(ex)
    finally:
        MongoDataAccess.close_connection(coll)
    

@router.post("/list")
async def get_entities_by_id(entity_list: List[str]= Body(..., alias='dataspaceList')):  # , access_token: str = Depends(get_lazy_token)):
    
    result: List[dict]
    result = list()
    
    try: 
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        # print(mfg_model)
        # found = coll.find({"role": role, "phase": phase})
        ids = [ObjectId(dataspaceId) for dataspaceId in entity_list]
        found = coll.find({"_id": {"$in": ids }})
        print(found)
        for preset in found:
            if "memberList" in preset:
                preset["members"] = len(preset["memberList"])
            else:
                preset["members"] = 0

            preset["id"] = str(preset["_id"])
            del preset["_id"]
            result.append(preset)
        
        return result
    except Exception as ex:
        raise_html_exception(ex)
    finally:
        MongoDataAccess.close_connection(coll)
    

@router.post("/save")  # , response_model=List[InputParamModel])
async def save_entity(entity: dict
                            = Body(..., title="A Dataspace model.",
                                   description="A Dataspace model to save into the database.")):
    upd_org: UpdateResult

    print("entity_save: Begin")
    try:
        db = MongoDataAccess.get_db()
        coll_ds = db[COLLECTION_NAME]
        # coll = get_db_collection(COLLECTION_NAME)

        now = datetime.now()
        entity["updatedAt"] = now
        
        if "id" not in entity or entity["id"] is None or len(entity["id"]) < 1:
            entity["id"] = None
            entity["createdAt"] = now
            entity["createdBy"] = entity["updatedBy"] 
            entity_id = ObjectId()
        else:
            entity_id = ObjectId(entity["id"]) 
        
        # alert_model = get_alert_model(alert, alert_id).dict(by_alias=True)
        entity["_id"] = entity_id
        del entity["id"]
        
        # Update User company Id
        coll_user = db[MongoCollections.USERS.value]

        result = {}
        with db.client.start_session() as session:
                # Start transaction
            with session.start_transaction():
                
                organization = entity["organization"]
                print(f"Insert Organization: {organization}")
                org_id = ObjectId()

                if "id" in organization:
                    if len(organization["id"]) > 0:
                        org_id = ObjectId(organization["id"])
                    del organization["id"]

                # Removing organization from the Dataspace object. It does not belog there.
                del entity["organization"]
                # Adding a new Organization to the Dataspace.
                entity["memberList"] = list()
                entity["memberList"].append(str(org_id))

                result_upd = coll_ds.replace_one({"_id": entity_id}, entity, True, session=session)
                print(f"Update Result: {result_upd.raw_result}")
                
                result = {
                    "acknowledged": result_upd.acknowledged,
                    "matchedCount": result_upd.matched_count,
                    "modifiedCount": result_upd.modified_count,
                    "upsertedId": str(entity_id),
                    "updatedAt": now.isoformat()
                    }

                # org_result = await Organizations.insert_entity(organization)
                # print(f"Insert Organization: {org_result}")
                coll_org = db[MongoCollections.ORGANIZATIONS.value]

                # Here we will create the company register and assign it to the dataspace created. 
                organization["dataspaceId"] = str(entity_id)
                organization["updatedBy"] = entity["updatedBy"]
                organization["createdBy"] = entity["updatedBy"]
                organization["createdAt"] = now
                organization["updatedAt"] = now
                organization["did"] = f"{LOCAL_DID}:{organization["name"]}"  #"did:web:localhost%3A7083:ds2"

                validation = {
                    "dataspaceId": str(entity_id),
                    "validated": True,
                    "validationDate": now,
                    "validationMethod": "owner",
                    "approvedBy": entity["updatedBy"]
                    }

                # Update the organization with the Dataspace Created.
                if "dataspaces" in organization and len(organization["dataspaces"]) > 0:
                    # Remove array item if exists.
                    coll_org.update({ "_id": org_id }, { "$pull": { "dataspaces": {"dataspaceId": str(entity_id) } } }, session=session)

                    # coll.update({ "_id": entity_id }, { "$push": { "dataspaces": dataspace } }, session=session)
                    upd_org = coll_org.update_one({"_id": org_id}, {"$set": organization, "$addToSet": { "dataspaces": validation } }, session=session)
                else:
                    # If the dataspaces array is null, initialize it.
                    organization["dataspaces"] = list()
                    organization["dataspaces"].append(validation )
                    upd_org = coll_org.update_one({"_id": org_id}, {"$set": organization}, upsert=True, session=session)    
                    

                print(f"Organization Upsert: {upd_org.raw_result}")
                
                print("Update the user with the Dataspace and the organization created.")
                print(f"Dataspace ID: {str(entity_id)} - Organization ID: {str(org_id)}")
                # Update the user with the Dataspace and the organization created.
                user_upd = coll_user.update_one({ "username": entity["updatedBy"] },
                                                { "$set": { "dataspaceId": str(entity_id), "authority": True,
                                                           "organizationId": str(org_id)} },
                                                session=session)
                print(f"User Update Result: { user_upd.raw_result }")

                # Link the Dataspace with the Organization. It needs to be here because we need the ID's of both.
                # link_result = MongoDataAccess.link_dataspace_organization(db, session, str(entity_id), str(org_id),
                #                                            "owner", entity["updatedBy"], entity["updatedBy"])
                #
                # print(f"Dataspace Organization link Result: { str(link_result) }")

                session.commit_transaction()


        return result 
    
    except Exception as ex:
        raise_html_exception(ex)
    finally:
        MongoDataAccess.close_db(db)


@router.post("/update")  # , response_model=List[InputParamModel])
async def update_entity(entity: dict
                            = Body(..., title="A Dataspace model.",
                                   description="A Dataspace model to update into the database.")):
    # , access_token: str = Depends(get_lazy_token)):
    print("entity_update: Begin")
    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        now = datetime.now()
        entity["updatedAt"] = now

        entity_id = ObjectId(entity["id"])
        del entity["id"]
        del entity["organization"]

        result_upd = coll.update_one({ "_id": entity_id }, { "$set": entity }, True)
        print(f"Update Result: {result_upd.raw_result}")

        return {
            "acknowledged": result_upd.acknowledged,
            "matchedCount": result_upd.matched_count,
            "modifiedCount": result_upd.modified_count,
            "updatedAt": now.isoformat()
            }

    except Exception as ex:
        raise_html_exception(ex)
    finally:
        MongoDataAccess.close_connection(coll)
        

@router.post("/validate-name")
async def validate_name(name: str = Body(...)):

    result = {"valid": False, "message": "Not inialized."}

    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)
        query = {"name": { "$regex": f".*{name}.*", "$options": 'i' }}

        result = coll.find_one(query)

        if result is None:
            result = { "valid": True, "message": "Name is available." }
        else:
            result = { "valid": False, "message": "Name already exists." }

        return result

    except Exception as ex:
        raise_html_exception(ex)
    finally:
        MongoDataAccess.close_connection(coll)


@router.post("/analize")
async def analize_description(description: str = Body("")):
    
    print("Description received: ", description)
    result = ""

    random_number = random.randint(1, 4)
    print("random_number - ", random_number)
    if random_number == 1:
        result= "Description too short. Assure that you describe your dataspace purpose to potencial consumers with precision."
    elif random_number == 2:
        result= "No sector identified in your description. Provide one and some of the players your dataspace already has enrolled."
    elif random_number == 3:
        result= "Describe the nature of the datasets what your workspace is offering."
    else:
        result= "Describe some of the participant roles that are part of your dataspace."

    return result


@router.post("/revoke-membership/{dataspace_id}")
async def revoke_membership(dataspace_id: str = Path(...), 
                            organization: dict = Body(...)):
    upd_org: UpdateResult
    upd_ds: UpdateResult
    upd_mem: UpdateResult
    
    print("revoke_membership: Begin")
    print("organization: ", organization)
    result = dict()
    try:
        
        db = MongoDataAccess.get_db()
        coll_ds = db[MongoCollections.DATASPACES.value]
        coll_org = db[MongoCollections.ORGANIZATIONS.value]
        coll_mem = db[MongoCollections.MEMBERSHIP_REQUEST.value]
        

        now = datetime.now()
        username = organization["updatedBy"]

        org_id = ObjectId(organization["id"])
        del organization["id"]

        mongo_org = coll_org.find_one({"_id": org_id})

        cred_obj = GenerateCredentials.GenerateCredentials()


        with db.client.start_session() as session:
            # Start transaction
            with session.start_transaction():
                
                # Remove credentials issued to the organization for this dataspace.
                credentials_removed = await cred_obj.revoke_credentials(mongo_org, dataspace_id)
                print(f"Credentials Removed: { str(credentials_removed) } ")
                result["credentialsRemoved"] = credentials_removed

                # Removing the Organization from the Dataspace.
                upd_query = {
                    "$pull": { "memberList": str(org_id) },
                    "$set": { "updatedAt": now, "updatedBy": username } 
                    }
                upd_ds = coll_ds.update_one({"_id": ObjectId(dataspace_id)}, upd_query, session=session)
                print(f"Dataspace Update Result: { upd_ds.raw_result } ")
                result["dataspaceUpdate"] = {
                    "nModified": upd_ds.raw_result["nModified"],
                    "ok": upd_ds.raw_result["ok"],
                    "updatedExisting": upd_ds.raw_result["updatedExisting"]
                    }

                # Removing the Dataspace from the Organization.
                upd_query = { 
                    "$pull": {
                        "dataspaces": { "dataspaceId": dataspace_id },  # Example condition for dataspaces
                        "credentials": { "verifiableCredentialId": { "$in": credentials_removed } } # Example condition for credentials
                    },
                    "$set": { "updatedAt": now, "updatedBy": username } 
                }
                upd_org = coll_org.update_one({ "_id": org_id }, upd_query, session=session)
                print(f"Organization Update Result: { upd_org.raw_result } ")
                
                result["organizationUpdate"] = {
                    "nModified": upd_org.raw_result["nModified"],
                    "ok": upd_org.raw_result["ok"],
                    "updatedExisting": upd_org.raw_result["updatedExisting"]
                    }
                
                upd_query = {
                    "$set": { "status": MembershipRequestStatus.REVOKED.value, 
                             "updatedAt": now,
                             "updatedBy": username,
                             "revokedDate": now,
                             "revokedBy": username
                             } 
                    }
                find_query = {"dataspaceId": dataspace_id, "organizationId": str(org_id), "status": "ACCEPTED" }

                upd_mem = coll_mem.update_one(find_query, upd_query, session=session)
                print(f"Membership Update Result: { upd_mem.raw_result } ")
                result["membershipUpdate"] = {
                    "nModified": upd_mem.raw_result["nModified"],
                    "ok": upd_mem.raw_result["ok"],
                    "updatedExisting": upd_mem.raw_result["updatedExisting"]
                    }

                print(result)

                session.commit_transaction()
                # session.abort_transaction()
                print("Revoke Credentials End - Result: ", result)

        print("revoke_membership: End")

        return fastapi_encode(result)

    except Exception as ex:
        raise_html_exception(ex)
    finally:
        MongoDataAccess.close_db(db)
