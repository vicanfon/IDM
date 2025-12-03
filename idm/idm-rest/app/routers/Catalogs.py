from fastapi import APIRouter

from ..components import MongoDataAccess

from ..utils.Constants import MongoCollections
from ..utils.Utils import raise_html_exception, fastapi_encode


COLLECTION_NAME = MongoCollections.CATALOGS.value
print("COLLECTION_NAME - ", COLLECTION_NAME)

router = APIRouter(
    prefix="/idm-api/catalogs",
    tags=["catalogs"],
    # dependencies=[Depends(get_token_header)],
    responses={404: {"description": "Not found"}},
)


@router.get("/")
#def test_auth(id_token: KeycloakIDToken=Security(auth.required)):
def test(): 
   return dict(message=f"Catalogs - Hello world!!")


@router.get("/get/type/{catalog_type}")
async def get_catalog(catalog_type: str):
    
    coll = None
    
    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        print("catalog_type: ", catalog_type)
        found = coll.find_one({"catalogType": catalog_type})
        
        return fastapi_encode(found)

    except Exception as ex:
        raise_html_exception(ex)
    
    finally:
        MongoDataAccess.close_connection(coll)



        