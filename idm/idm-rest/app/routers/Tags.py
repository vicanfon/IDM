from abc import update_abstractmethods
from fastapi import APIRouter, Body, Path
from typing import List

from fastapi.datastructures import QueryParams

from ..components import MongoDataAccess

from ..utils.Constants import MongoCollections
from ..utils.Utils import raise_html_exception, fastapi_encode


COLLECTION_NAME = MongoCollections.TAGS.value
print("COLLECTION_NAME - ", COLLECTION_NAME)

router = APIRouter(
    prefix="/idm-api/tags",
    tags=["tags"],
    # dependencies=[Depends(get_token_header)],
    responses={404: {"description": "Not found"}},
)


@router.get("/")
#def test_auth(id_token: KeycloakIDToken=Security(auth.required)):
def test_auth(): 
   return dict(message=f"Tags - Hello world!!")



@router.get("/list/{tag_type}/{limit}/{search_text}")
async def search_tags(tag_type: str, limit: int, search_text: str):
    
    coll = None
    
    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        print("catalog_type: ", tag_type)

        query = {"tagType": tag_type, "text": { "$regex": f".*{search_text}.*", "$options": 'i' }}
        sort = {"sortWeight": -1, "text": 1}
        
        found = coll.find(query).sort(sort).limit(limit)

        
        return fastapi_encode([item["text"] for item in found])

    except Exception as ex:
        raise_html_exception(ex)
    
    finally:
        MongoDataAccess.close_connection(coll)


@router.post("/save/{tag_type}")
async def save_tag_list(tag_type: str = Path(...), tag_list: List[str] = Body(..., alias="tagList")):
    
    coll = None
    result = list()
    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        print("catalog_type: ", tag_list)

        for tag in tag_list:
            
            upd_result = coll.update_one(
                {"text": tag}, 
                {"$inc": {"sortWeight": 1}, "$setOnInsert": {"sortWeight": 0, "tagType": tag_type}}, 
                upsert=True)

            result.append({
                "acknowledged": upd_result.acknowledged, 
                "didUpsert": upd_result.did_upsert, 
                "matchedCount": upd_result.matched_count, 
                "modifiedCount": upd_result.modified_count, 
                "upsertedId": upd_result.upserted_id
            })
         
        return fastapi_encode(result)

    except Exception as ex:
        raise_html_exception(ex)
    
    finally:
        MongoDataAccess.close_connection(coll)


@router.get("/update/{tag_type}/{tag}/{quantity}")
async def increase_tag(tag_type: str = Path(...), 
                       tag: str = Path(..., alias="tag"),
                       quantity: int = Path(..., alias="quantity")
                       ):
    
    coll = None
    result = dict()
    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        print("catalog_type: ", tag_type)

        if tag and len(tag) > 0:
            
            upd_result = coll.update_one(
                {"tagType": tag_type, "text":{ "$regex": "^"+tag+"$", "$options": 'i' }},
                {"$inc": {"sortWeight": quantity}})

            result = {
                "acknowledged": upd_result.acknowledged, 
                "didUpsert": upd_result.did_upsert, 
                "matchedCount": upd_result.matched_count, 
                "modifiedCount": upd_result.modified_count, 
                "upsertedId": upd_result.upserted_id
            }

            if upd_result.modified_count == 0:
                new_tag = { 
                    "text": tag, 
                    "tagType": tag_type, 
                    "sortWeight": 0
                }
                ins_result = coll.insert_one(new_tag)

                result = {
                    "acknowledged": ins_result.acknowledged,
                    "insertedId": ins_result.inserted_id
                }
        
        return fastapi_encode(result)

    except Exception as ex:
        raise_html_exception(ex)
    
    finally:
        MongoDataAccess.close_connection(coll)


