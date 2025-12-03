from datetime import datetime

from bson.objectid import ObjectId
from typing import List
from fastapi import APIRouter, Body

from ..components import MongoDataAccess

from ..utils.Constants import MongoCollections
from ..utils.Utils import raise_html_exception


COLLECTION_NAME = MongoCollections.CREDENTIALS.value
print("COLLECTION_NAME - ", COLLECTION_NAME)

router = APIRouter(
    prefix="/idm-api/credentials",
    tags=["credentials"],
    # dependencies=[Depends(get_token_header)],
    responses={404: {"description": "Not found"}},
)


@router.get("/")
#def test_auth(id_token: KeycloakIDToken=Security(auth.required)):
def test_auth(): 
   return dict(message=f"Dataspace - Hello world!!")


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


@router.post("/insert")  
async def insert_entity(entity: dict
                            = Body(..., title="A Credentials model.",
                                   description="A Credentials model to save into the database.")):
    
    print("entity_save: Begin")
    coll = None

    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        now = datetime.now()
        entity["createdAt"] = now
        entity["createdBy"] = entity["updatedBy"]
        entity["updatedAt"] = now
        
        result_ins = coll.insert_one(entity)

        result = {
            "acknowledged": result_ins.acknowledged,
            "insertedId": str(result_ins.inserted_id),
            "updatedAt": now.isoformat()
            }

        print(f"Update Result: {result}")
        
        return result

    except Exception as ex:
        raise_html_exception(ex)

    finally:
        MongoDataAccess.close_connection(coll)
