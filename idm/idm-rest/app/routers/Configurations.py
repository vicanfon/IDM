from datetime import datetime

from bson.objectid import ObjectId
from typing import List
from fastapi import APIRouter, Depends, Body, HTTPException, status 
from pymongo.results import DeleteResult  
# from ..models.AlertModels import AlertModelUI 

from ..components import MongoDataAccess
from ..utils.Constants import MongoCollections
from ..utils.Utils import raise_html_exception

COLLECTION_NAME = MongoCollections.CONFIGURATIONS.value

print("COLLECTION_NAME - ", COLLECTION_NAME)

router = APIRouter(
    prefix="/idm-api/configuration",
    tags=["configuration"],
    # dependencies=[Depends(get_token_header)],
    responses={404: {"description": "Not found"}},
)

@router.get("/")
def test_auth(): 
   return dict(message=f"DS2 Configuration - Hello world!!")


@router.get("/entity/{name}")
async def get_entity(name: str):  # , access_token: str = Depends(get_lazy_token)):
    result = {}
    print(f"Entity Name - {name}")
    
    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)
        
        found = coll.find_one({"entity": name})
        # found = coll.find({"entity": name}).limit(1)
        # print(list(found))
        if found:
            result = found
            result["id"] = str(result["_id"])
            del result["_id"]
        
        print(list(result))

        return result
    
    except Exception as ex:
        raise_html_exception(ex)
    finally:
        MongoDataAccess.close_connection(coll)