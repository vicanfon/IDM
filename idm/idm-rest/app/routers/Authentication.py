from datetime import datetime

from bson.objectid import ObjectId
from typing import List
from fastapi import APIRouter, Depends, Body, HTTPException, status 
from pymongo.results import DeleteResult  
# from ..models.AlertModels import AlertModelUI 

from ..components import MongoDataAccess
from ..utils.Constants import MongoCollections
from ..utils.Utils import raise_html_exception

COLLECTION_NAME = MongoCollections.USERS.value

print("COLLECTION_NAME - ", COLLECTION_NAME)

router = APIRouter(
    prefix="/idm-api/authentication",
    tags=["authentication"],
    # dependencies=[Depends(get_token_header)],
    responses={404: {"description": "Not found"}},
)

@router.get("/")
def test_auth(): 
   return dict(message=f"DS2 Authentication  - Hello world!!")


@router.post("/login")
async def login(authentication: dict):
    result = {}
    print(f"Authentication - {authentication}")
    
    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)
        
        found = coll.find_one({"username": authentication["username"], "password": authentication["password"]})
        # found = coll.find({"entity": name}).limit(1)
        # print(list(found))
        if found:
            result = found
            result["authenticated"] = True

            result["id"] = str(result["_id"])
            
            del result["_id"]
            del result["password"]
        else:
            result["authenticated"] = False
            result["username"] = None
            result["dataspace"] = None
            result["organizationId"] = None

        
        print(result)

        return result
    
    except Exception as ex:
        raise_html_exception(ex)
    finally:
        MongoDataAccess.close_connection(coll)


@router.post("/get/user")
async def get_user(user: dict):
    result = {}
    print(f"Authentication - {user}")
    
    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)
        
        found = coll.find_one({"username": user["username"]})
        # found = coll.find({"entity": name}).limit(1)
        # print(list(found))
        if found:
            result = {k: v for k, v in found.items()}
            result["authenticated"] = True

            result["id"] = str(result["_id"])
            
        else:
            result = {
                "username": user["username"],
                "password": user["username"],
                "dataspaceId": None,
                "email": user["email"],
                "firstName": user["firstName"],
                "lastName": user["lastName"],
                "organizationName": "",
                "authority": False,
                "organizationId": None
                }

            result_ins = coll.insert_one(result)
            
            result["authenticated"] = True
            result["id"] = str(result_ins.inserted_id)
        
        del result["_id"]
        del result["password"]
    
        print(result)

        return result
    
    except Exception as ex:
        raise_html_exception(ex)
    finally:
        MongoDataAccess.close_connection(coll)
