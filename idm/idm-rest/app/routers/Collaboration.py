from ast import Constant, alias
from datetime import datetime
from mailbox import Message

from bson.objectid import ObjectId
from typing import List, final
from fastapi import APIRouter, Body

from ..components import MongoDataAccess
from ..components import ComplexQuery

from ..models.CollaborationModels import CollaborationRequestModel
from ..models.CollaborationModels import CollaborationDecisionModel
from ..models.CollaborationModels import CollaborationRemoveModel

from ..utils.Constants import MongoCollections, CollaborationStatus, CollaborationRequestStatus
from ..utils.Utils import raise_html_exception

          
router = APIRouter(
    prefix="/idm-api/collaboration",
    tags=["collaboration"],
    # dependencies=[Depends(get_token_header)],
    responses={404: {"description": "Not found"}},
)


@router.get("/")
#def test_auth(id_token: KeycloakIDToken=Security(auth.required)):
def test_auth(): 
   return dict(message=f"Collaboration - Hello world!!")


@router.get("/item/{dataspace_own}/{dataspace_remote}")
async def get_collaboration_by_dataspaces(dataspace_own: str,
                            dataspace_remote: str):
    result = dict()
    db = None

    try:
        db = MongoDataAccess.get_db()
        coll = db[MongoCollections.COLLABORATION.value]

        # print(mfg_model)
        found = coll.find_one({"$or": [
            {"dataspaceA": ObjectId(dataspace_own), "dataspaceB": ObjectId(dataspace_remote), "status": CollaborationStatus.ACTIVE.value},
            {"dataspaceA": ObjectId(dataspace_remote), "dataspaceB": ObjectId(dataspace_own), "status": CollaborationStatus.ACTIVE.value}
            ]})
        
        if found: 
            result = {k: v for k, v in found.items()}
            result["id"] = str(result["_id"])
            del result["_id"]
            
            ds_id = result["dataspaceA"]
            if result["dataspaceA"] == ObjectId(dataspace_own):
                ds_id = result["dataspaceB"]
            
            coll_ds = db[MongoCollections.DATASPACES.value]
            
            result["dataspace"] = coll_ds.find_one({"_id": ds_id})
            result["dataspace"]["id"] = str(result["dataspace"]["_id"])
            del result["dataspace"]["_id"]
            
            result["dataspaceA"] = str(result["dataspaceA"])
            result["dataspaceB"] = str(result["dataspaceB"])
            result["collaborationRequestId"] = str(result["collaborationRequestId"])
            
        print(result)
        return result

    except Exception as ex:
        raise_html_exception(ex)
    
    finally:
        MongoDataAccess.close_connection(coll)


@router.get("/by-dataspace/{dataspace_id}")
async def get_collaboration_by_dataspace_id(dataspace_id: str):
    result = list()

    db = None
    try: 
        #coll = get_db_collection(MongoCollections.COLLABORATION_REQUEST.value)
        db = MongoDataAccess.get_db()
        coll_coll = db[MongoCollections.COLLABORATION.value]

        # print(mfg_model)
        found = coll_coll.find({"$or": [ { "dataspaceA": ObjectId(dataspace_id)}, { "dataspaceB": ObjectId(dataspace_id) } ] } )
        
        for collaboration in found:
            
            collaboration["id"] = str(collaboration["_id"])
            del collaboration["_id"]
            
            ds_id = None
            if collaboration["dataspaceA"] == ObjectId(dataspace_id):
                ds_id = collaboration["dataspaceB"]
            else:
                ds_id = collaboration["dataspaceA"]

            coll_ds = db[MongoCollections.DATASPACES.value]
            
            collaboration["dataspace"] = coll_ds.find_one({"_id": ds_id})
            collaboration["dataspace"]["id"] = str(collaboration["dataspace"]["_id"])
            del collaboration["dataspace"]["_id"]
            
            collaboration["dataspaceA"] = str(collaboration["dataspaceA"])
            collaboration["dataspaceB"] = str(collaboration["dataspaceB"])
            collaboration["collaborationRequestId"] = str(collaboration["collaborationRequestId"])
            
            # print(collaboration)
            result.append(collaboration)

        return result

    except Exception as ex:
        raise_html_exception(ex)
    
    finally:
        MongoDataAccess.close_db(db)


@router.get("/request/by-dataspace/{dataspace_id}")
async def get_request_by_dataspaces(dataspace_id: str):
    result = list()

    print(f"Dataspace: {dataspace_id}")
    db = None

    try: 
        #coll = get_db_collection(MongoCollections.COLLABORATION_REQUEST.value)
        db = MongoDataAccess.get_db()

        coll_request = db[MongoCollections.COLLABORATION_REQUEST.value]
        
        #We need to get the request that involves the both dataspaces
        found = coll_request.find({"$or":[ 
            { "request.dataspaceId": ObjectId(dataspace_id)}, 
            { "approve.dataspaceId": ObjectId(dataspace_id)}]})
        
        
        for request in found:
            
            request["id"] = str(request["_id"])
            del request["_id"]
            
            coll_ds = db[MongoCollections.DATASPACES.value]

            ds_id = None
            if request["request"]["dataspaceId"] == ObjectId(dataspace_id):
                ds_id = request["approve"]["dataspaceId"]
            else:
                ds_id = request["request"]["dataspaceId"]
            
            ds = coll_ds.find_one({"_id": ds_id})
            
            request["dataspace"] =  {k: v for k, v in ds.items()}
            request["dataspace"]["id"] = str(ds["_id"])
            del request["dataspace"]["_id"]

            request["request"]["dataspaceId"] = str(request["request"]["dataspaceId"])
            request["approve"]["dataspaceId"] = str(request["approve"]["dataspaceId"])

            result.append(request)
        
        return result

    except Exception as ex:
        raise_html_exception(ex)

    finally:
        MongoDataAccess.close_db(db)


@router.get("/request/{requester_id}/{approver_id}")
async def get_request_by_requester(requester_id: str, approver_id: str):  # , access_token: str = Depends(get_lazy_token)):
    request = dict()

    print(f"Dataspace A: {requester_id}")
    print(f"Dataspace B: {approver_id}")
    
    db = None
    try: 
        #coll = get_db_collection(MongoCollections.COLLABORATION_REQUEST.value)
        db = MongoDataAccess.get_db()

        coll_request = db[MongoCollections.COLLABORATION_REQUEST.value]
        
        #We need to get the request that involves the both dataspaces
        found = coll_request.find_one({"$or":[ 
            {"request.dataspaceId": ObjectId(requester_id), "approve.dataspaceId": ObjectId(approver_id), "status": "REQUESTED"}, 
            {"request.dataspaceId": ObjectId(approver_id), "approve.dataspaceId": ObjectId(requester_id), "status": "REQUESTED"}]})
        
        
        if found:
            request = {k: v for k, v in found.items()}
            request["id"] = str(request["_id"])
            del request["_id"]
            
            coll_ds = db[MongoCollections.DATASPACES.value]

            requester_id = request["request"]["dataspaceId"]
            dsr = coll_ds.find_one({"_id": requester_id})
            
            request["request"]["dataspaceId"] = str(requester_id)
            request["request"]["dataspace"] =  {k: v for k, v in dsr.items()}
            request["request"]["dataspace"]["id"] = str(request["request"]["dataspace"]["_id"])
            del request["request"]["dataspace"]["_id"]

            approver_id = request["approve"]["dataspaceId"]
            dsa = coll_ds.find_one({"_id": approver_id})
            
            request["approve"]["dataspaceId"] = str(approver_id)
            request["approve"]["dataspace"] =  {k: v for k, v in dsa.items()}
            request["approve"]["dataspace"]["id"] = str(request["approve"]["dataspace"]["_id"])
            del request["approve"]["dataspace"]["_id"]

    
        return request

    except Exception as ex:
        raise_html_exception(ex)

    finally:
        MongoDataAccess.close_db(db)


@router.get("/dataspaces/approved/{dataspace_id}")
async def approved_dataspaces(dataspace_id: str):
    
    result: List[dict]
    result = list()
    
    db = None

    try:
        db = MongoDataAccess.get_db()

        coll_collaboration = db[MongoCollections.COLLABORATION.value]
        # Retrieve _id values from the two collections
        ids_from_approvedA = coll_collaboration.find({"dataspaceA": ObjectId(dataspace_id), "status": CollaborationStatus.ACTIVE.value}).distinct("dataspaceB")
        ids_from_approvedB = coll_collaboration.find({"dataspaceB": ObjectId(dataspace_id), "status": CollaborationStatus.ACTIVE.value}).distinct("dataspaceA")

        # Combine _id values from both collections into one list
        included_ids = list(ids_from_approvedA) + list(ids_from_approvedB) 

        if len(included_ids) > 0:
            # Query main collection to exclude documents with these _id values
            query = {
                "_id": {"$in": included_ids}  # Filter out _id values in excluded_ids
            }

            # Retrieve the documents
            results = ComplexQuery.dataspaces_list(db, query)
            # results = db[MongoCollections.DATASPACES.value].find(query)
                
            for dataspace in results:
                # print(dataspace)
                dataspace["id"] = str(dataspace["_id"])
                del dataspace["_id"]
                result.append(dataspace)
    
        return result

    except Exception as ex:
        raise_html_exception(ex)
    finally:
        MongoDataAccess.close_db(db)


@router.get("/dataspaces/available/{dataspace_id}")
async def available_dataspaces(dataspace_id: str):
    
    result: List[dict]
    result = list()
    
    db = None

    try: 
        db = MongoDataAccess.get_db()

        coll_request = db[MongoCollections.COLLABORATION_REQUEST.value]
        coll_collaboration = db[MongoCollections.COLLABORATION.value]
        
        # Retrieve _id values from the two collections
        ids_from_requestA = coll_request.find({"request.dataspaceId": ObjectId(dataspace_id), "status": CollaborationRequestStatus.REQUESTED.value}).distinct("approve.dataspaceId")
        ids_from_requestB = coll_request.find({"approve.dataspaceId": ObjectId(dataspace_id), "status": CollaborationRequestStatus.REQUESTED.value}).distinct("request.dataspaceId")
        ids_from_approvedA = coll_collaboration.find({"dataspaceA": ObjectId(dataspace_id), "status": CollaborationStatus.ACTIVE.value}).distinct("dataspaceB")
        ids_from_approvedB = coll_collaboration.find({"dataspaceB": ObjectId(dataspace_id), "status": CollaborationStatus.ACTIVE.value}).distinct("dataspaceA")

        # Combine _id values from both collections into one list
        excluded_ids = list(ids_from_requestA) + list(ids_from_requestB) + list(ids_from_approvedA) + list(ids_from_approvedB) 

        # Query main collection to exclude documents with these _id values
        query = {
            "_id": {"$nin": excluded_ids},  # Filter out _id values in excluded_ids
            "accessLevel": { "$gt": 0 }  # Only include public dataspaces
        }

        # Retrieve the documents
        results = ComplexQuery.dataspaces_list(db, query)

        for dataspace in results:
            # print(dataspace)
            dataspace["id"] = str(dataspace["_id"])
            del dataspace["_id"]
            result.append(dataspace)
    
        return result

    except Exception as ex:
        raise_html_exception(ex)

    finally:
        MongoDataAccess.close_db(db)
    
@router.get("/dataspaces/quick-search/{dataspace_id}/{text}")
async def quick_search_available_dataspaces(dataspace_id: str, text: str):
    
    result: List[dict]
    result = list()
    
    db = None

    try: 
        db = MongoDataAccess.get_db()

        coll_request = db[MongoCollections.COLLABORATION_REQUEST.value]
        coll_collaboration = db[MongoCollections.COLLABORATION.value]
        
        # Retrieve _id values from the two collections
        ids_from_requestA = coll_request.find({"request.dataspaceId": ObjectId(dataspace_id), "status": CollaborationRequestStatus.REQUESTED.value}).distinct("approve.dataspaceId")
        ids_from_requestB = coll_request.find({"approve.dataspaceId": ObjectId(dataspace_id), "status": CollaborationRequestStatus.REQUESTED.value}).distinct("request.dataspaceId")
        ids_from_approvedA = coll_collaboration.find({"dataspaceA": ObjectId(dataspace_id), "status": CollaborationStatus.ACTIVE.value}).distinct("dataspaceB")
        ids_from_approvedB = coll_collaboration.find({"dataspaceB": ObjectId(dataspace_id), "status": CollaborationStatus.ACTIVE.value}).distinct("dataspaceA")

        # Combine _id values from both collections into one list
        excluded_ids = list(ids_from_requestA) + list(ids_from_requestB) + list(ids_from_approvedA) + list(ids_from_approvedB) 

        # Query main collection to exclude documents with these _id values
        text_search = {
            "$or": [{ "name": { "$regex": text, "$options": "i" } },
                    { "properties.description": { "$regex": text, "$options": "i" } },
                    { "properties.tagList": { "$regex": text, "$options": "i" } },
                    { "properties.industrialSector.text": { "$regex": text, "$options": "i" } }
            ]
        }
        query = { "$and": [
            {"_id": {"$nin": excluded_ids}},  # Filter out _id values in excluded_ids
            {"accessLevel": { "$gt": 0 }},  # Only include public dataspaces
            text_search
        ]}
        
        # Retrieve the documents
        results = ComplexQuery.dataspaces_list(db, query)

        for dataspace in results:
            # print(dataspace)
            dataspace["id"] = str(dataspace["_id"])
            del dataspace["_id"]
            result.append(dataspace)
    
        return result

    except Exception as ex:
        raise_html_exception(ex)

    finally:
        MongoDataAccess.close_db(db)


@router.post("/dataspaces/search/{dataspace_id}")
async def advanced_search_available_dataspaces(dataspace_id: str, search: dict):
    
    result: List[dict]
    result = list()
    
    db = None

    try: 
        print("Search ", str(search))
        print("Search ", search)
        db = MongoDataAccess.get_db()

        coll_request = db[MongoCollections.COLLABORATION_REQUEST.value]
        coll_collaboration = db[MongoCollections.COLLABORATION.value]
        
        # Retrieve _id values from the two collections
        ids_from_requestA = coll_request.find({"request.dataspaceId": ObjectId(dataspace_id), "status": CollaborationRequestStatus.REQUESTED.value}).distinct("approve.dataspaceId")
        ids_from_requestB = coll_request.find({"approve.dataspaceId": ObjectId(dataspace_id), "status": CollaborationRequestStatus.REQUESTED.value}).distinct("request.dataspaceId")
        ids_from_approvedA = coll_collaboration.find({"dataspaceA": ObjectId(dataspace_id), "status": CollaborationStatus.ACTIVE.value}).distinct("dataspaceB")
        ids_from_approvedB = coll_collaboration.find({"dataspaceB": ObjectId(dataspace_id), "status": CollaborationStatus.ACTIVE.value}).distinct("dataspaceA")

        # Combine _id values from both collections into one list
        excluded_ids = list(ids_from_requestA) + list(ids_from_requestB) + list(ids_from_approvedA) + list(ids_from_approvedB) 

        # Query main collection to exclude documents with these _id values
        
        text_search = list()
        
        if search["name"] is not None and len(search["name"]) > 0 :
            text_search.append({ "name": { "$regex": search["name"], "$options": "i" } })
        
        if search["description"] is not None and len(search["description"]) > 0 :
            text_search.append({ "properties.description": { "$regex": search["description"], "$options": "i" } })
        
        if search["industrialSector"] is not None and isinstance(search["industrialSector"], list) and len(search["industrialSector"]) > 0 :
            text_search.append({ "properties.industrialSector.text": { "$in": search["industrialSector"] } })
        
        if search["tags"] is not None and isinstance(search["tags"], list) and len(search["tags"]) > 0 :
            #{ "properties.tagList": { "$in": search.tags} },
            text_search.append({ "$expr": {"$gt": [ { "$size": { "$setIntersection": ["$properties.tagList", search["tags"]] } }, 0 ] }})
            
        if len(text_search) == 0:
            # If no search criteria, return all public dataspaces with name field
            text_search.append({ "name": { "$exists": True } }) 
       
        or_query = { "$or": text_search}
        
        query = { "$and": [
            {"_id": {"$nin": excluded_ids}},  # Filter out _id values in excluded_ids
            {"accessLevel": { "$gt": 0 }},  # Only include public dataspaces
            or_query
        ]}
        
        # Retrieve the documents
        results = ComplexQuery.dataspaces_list(db, query)

        for dataspace in results:
            # print(dataspace)
            dataspace["id"] = str(dataspace["_id"])
            del dataspace["_id"]
            result.append(dataspace)
    
        print("result", result)

        return result

    except Exception as ex:
        raise_html_exception(ex)

    finally:
        MongoDataAccess.close_db(db)


@router.get("/dataspaces/requested/{dataspace_id}")
async def requested_dataspaces(dataspace_id: str):
    
    result: List[dict]
    result = list()

    db = None
    try:
        db = MongoDataAccess.get_db()

        coll_request = db[MongoCollections.COLLABORATION_REQUEST.value]

        # Retrieve _id values from the two collections
        ids_from_requestA = coll_request.find({"request.dataspaceId": ObjectId(dataspace_id), "status": CollaborationRequestStatus.REQUESTED.value}).distinct("approve.dataspaceId")
        ids_from_requestB = coll_request.find({"approve.dataspaceId": ObjectId(dataspace_id), "status": CollaborationRequestStatus.REQUESTED.value}).distinct("request.dataspaceId")
        
        # Combine _id values from both collections into one list
        included_ids = list(ids_from_requestA) + list(ids_from_requestB)

        print("requested_dataspaces - included_ids: ", included_ids)
        if len(included_ids) > 0:
            # Query main collection to exclude documents with these _id values
            query = {
                "_id": {"$in": included_ids}  # Filter out _id values in excluded_ids
            }
            print("requested_dataspaces - query : ", included_ids)
            # Retrieve the documents
            results = ComplexQuery.dataspaces_list(db, query)
            # results = db[MongoCollections.DATASPACES.value].find(query)
                
            for dataspace in results:
                # print(dataspace)
                dataspace["id"] = str(dataspace["_id"])
                del dataspace["_id"]
                result.append(dataspace)
    
        return result

    except Exception as ex:
        raise_html_exception(ex)
    finally:
        MongoDataAccess.close_db(db)


@router.post("/decision")
async def decision(decision: CollaborationDecisionModel
                             = Body(..., title="A Dataspace model.",
                                   description="A Dataspace model to update into the database.")):
    # , access_token: str = Depends(get_lazy_token)):
    result = dict()

    print("entity_update: Begin")
    db = None
    try:
        db = MongoDataAccess.get_db()

        coll_request = db[MongoCollections.COLLABORATION_REQUEST.value]

        now = datetime.now()
        entity_id = ObjectId(decision.coll_request_id)
        
        if decision.decision == CollaborationRequestStatus.REJECTED.value:
            # Reject collaboration
            entity = {
                "resolvedAt": now,
                "status": decision.decision,
                "approve.username": decision.username,
                "approve.decisionDate": now,
                "updatedAt": now,
                "updatedBy": decision.username
                }

            command = { "$set": entity }
            result_upd = coll_request.update_one({"_id": entity_id}, command)

            print(f"Update Result: {result_upd.raw_result}")
            
            result = {
                "acknowledged": result_upd.acknowledged,
                "matchedCount": result_upd.matched_count,
                "modifiedCount": result_upd.modified_count,
                "updatedAt": now.isoformat()
                }
        
        elif decision.decision == CollaborationRequestStatus.APPROVED.value:

            #Get the collaboration request data
            mongo_entity = coll_request.find_one({"_id": entity_id })
            
            if mongo_entity:

                # Approve collaboration
                entity = {
                    "resolvedAt": now,
                    "status": decision.decision,
                    "approve.username": decision.username,
                    "approve.decisionDate": now,
                    "updatedAt": now,
                    "updatedBy": decision.username
                    }
            
                command = { "$set": entity }
                result_upd = coll_request.update_one({"_id": entity_id}, command)
            
                print(f"Update Result: {result_upd.raw_result}")

                #Insert new collaboration
                collaboration_coll = db[MongoCollections.COLLABORATION.value]
                
                collaboration_obj = {
                  "establishedAt": now,
                  "expirationDate": now.replace(year=now.year + 1),
                  "status": CollaborationStatus.ACTIVE,
                  "dataspaceA": ObjectId(mongo_entity["request"]["dataspaceId"]),
                  "dataspaceB": ObjectId(mongo_entity["approve"]["dataspaceId"]),
                  "collaborationRequestId": entity_id,
                  "createdAt": now,
                  "updatedAt": now
                  #"createdBy": ,"updatedBy":
                }

                result_ins = collaboration_coll.insert_one(collaboration_obj)

                result = {
                "acknowledged": result_ins.acknowledged,
                "insertedId": str(result_ins.inserted_id),
                "updatedAt": now.isoformat()
                }
            
        else:
            raise Exception(f"The Collaboration Request with id '{str(entity_id)}' was not found.")
                

        return result

    except Exception as ex:
        raise_html_exception(ex)

    finally:
        MongoDataAccess.close_db(db)


@router.post("/remove") 
async def collaboration_remove(remove: CollaborationRemoveModel):
    
    result = dict() # CollaborationInsertModel(insertedId=-1, acknowledged=False, success=False, message="")
    print("collaboration_request: Begin")
    # print("collaboration_id: ", remove.collaboration_id)
    
    coll = None

    try:
        coll = MongoDataAccess.get_db_collection(MongoCollections.COLLABORATION.value)

        entity_id = ObjectId(remove.collaboration_id)
        now = datetime.now()
        
        query = { "$set": {
            "status": CollaborationStatus.CANCELLED.value,
            "cancelledBy": remove.username,
            "updatedAt": now,
            "updatedBy": remove.username
            }
        }
        
        upd_result = coll.update_one({"_id": entity_id}, query)
        print(f"Update Result: {upd_result.raw_result}")

        result = {
            "acknowledged": upd_result.acknowledged,
            "matchedCount":  upd_result.matched_count,
            "modifiedCount": upd_result.modified_count,
            "updatedId": upd_result.upserted_id,
            "updatedAt": now.isoformat()
        }
    
        return result

    except Exception as ex:
        raise_html_exception(ex)
    finally:
        MongoDataAccess.close_connection(coll)


@router.post("/request") 
async def collaboration_request(collaboration: CollaborationRequestModel
                            = Body(..., title="A Dataspace model.",
                                   description="A Dataspace model to save into the database.")
                            ):
    
    result = dict() # CollaborationInsertModel(insertedId=-1, acknowledged=False, success=False, message="")
    print("collaboration_request: Begin")
    # print(collaboration)
    
    coll = None 

    try:
        
        coll = MongoDataAccess.get_db_collection(MongoCollections.COLLABORATION_REQUEST.value)
        query = { "$or": [{"dataspaceA": ObjectId(collaboration.requestedByDataspace), "dataspaceB": ObjectId(collaboration.requestedToDataspace)},
                         {"dataspaceA": ObjectId(collaboration.requestedToDataspace), "dataspaceA": ObjectId(collaboration.requestedByDataspace)}]
                 }
        
        found = coll.find_one(query)
        if found:
            result["success"] = False  
            result["message"] = f"The collaboration already exits with Id {str(found["_id"])}"
            return result

        now = datetime.now()
        entity = {
            "status": CollaborationRequestStatus.REQUESTED.value,
            "resolvedAt": None,
            "request": {
                "dataspaceId": ObjectId(collaboration.requestedByDataspace),
                "username": collaboration.requestedByUser,
                "requestDate": now
            },
            "approve": {
                "dataspaceId": ObjectId(collaboration.requestedToDataspace),
                "username": None,
                "decisionDate": None
            },
            "createdAt": now,
            "createdBy": collaboration.requestedByUser,
            "updatedAt": now,
            "updatedBy": collaboration.requestedByUser,
        }
        
        result_add = coll.insert_one(entity)
        
        result = {
            "acknowledged": result_add.acknowledged,
            "insertedId":  str(result_add.inserted_id),
            "success": True,
            "message": "Collaboration Requested Successfully.",
            "updatedAt": now.isoformat()
        }
    
        print(f"Insert Result: {result}")

        return result

    except Exception as ex:
        raise_html_exception(ex)

    finally:
        MongoDataAccess.close_connection(coll)