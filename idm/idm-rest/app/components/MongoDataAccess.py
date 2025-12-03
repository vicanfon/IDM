import os 
import logging

from datetime import datetime
from pymongo import MongoClient
# from pymongo.results import DeleteResult
from pymongo.database import Database
from pymongo.collection import Collection
from pymongo.client_session import ClientSession

from bson.objectid import ObjectId
from pymongo.results import UpdateResult

from ..utils.Constants import MongoCollections

MONGO_SERVER = os.environ.get("MONGO_SERVER", "mongo")
MONGO_PORT = os.environ.get("MONGO_PORT", "27017")
DATABASE_RA = os.environ.get("MONGO_DATABASE", "ds2Db")

def get_db() -> Database:
 
    # Create a connection using MongoClient. You can import MongoClient or use pymongo.MongoClient
    client = MongoClient(f"mongodb://{MONGO_SERVER}:{MONGO_PORT}/")

    # Create the database for our example (we will use the same database throughout the tutorial
    dbname = client[DATABASE_RA] # Database
    
    return dbname 


def close_db(db: Database):
 
    try:
        logging.debug('Closing database connection')
        if db is not None and db.client is not None:
            db.client.close()
    except Exception as ex:
        logging.error('Database - close_connection - An error occurred.')
        logging.error(f"Error: {ex}")


def get_db_collection(col_name) -> Collection:
 
    # Create a connection using MongoClient. You can import MongoClient or use pymongo.MongoClient
    client = MongoClient(f"mongodb://{MONGO_SERVER}:{MONGO_PORT}/")

    # Create the database for our example (we will use the same database throughout the tutorial
    dbname = client[DATABASE_RA] # Database
    
    col = dbname[col_name]
    
    return col

def close_connection(coll: Collection): 
    try:
        logging.debug('Closing database connection')
        if coll is not None and coll.database is not None and coll.database.client is not None:
            coll.database.client.close()
    except Exception as ex:
        logging.error('Database - close_connection - An error occurred.')
        logging.error(f"Error: {ex}")

        
# logging.debug('This is a debug message')
# logging.info('This is an info message')
# logging.warning('This is a warning message')
# logging.error('This is an error message')
# logging.critical('This is a critical message')


def link_dataspace_organization(db: Database, session: ClientSession, 
                                dataspace_id: str, organization_id: str, 
                                validationMethod: str, updated_by: str, approved_by: str):
    result_upd: UpdateResult
    result: dict 

    result = dict()

    print(f"dataspace_id: {dataspace_id}, organization_id: {organization_id}")
    # Update the organization with validation success.
    coll_org = db[MongoCollections.ORGANIZATIONS.value]
    coll_ds = db[MongoCollections.DATASPACES.value]

    now = datetime.now()
    org_bid = ObjectId(organization_id)
    organization = coll_org.find_one({ "_id": org_bid }, session=session)
    print(f"Organization Found: {organization}")
    
    ds_bid = ObjectId(dataspace_id)
    dataspace = coll_ds.find_one({ "_id": ds_bid }, session=session)
    print(f"Dataspace Found: {dataspace}")

    org_entity = { 
        "updatedAt": now,
        "updatedBy": updated_by
        }
    # , "did": f"{LOCAL_DID}:{organization["name"]}"  #"did:web:localhost%3A7083:ds2" #Name is comming from the calling Method.

    valdation = {
        "dataspaceId": dataspace_id,
        "validated": True,
        "validationDate": now,
        "validationMethod": validationMethod,
        "approvedBy": approved_by
        }
    
    ds_upd = {"raw_result": "Initialized"}
                
    # Update the Organization with the Dataspace.
    print(f"Organization Entity to Update: {org_entity}")
    if "dataspaces" not in organization or organization["dataspaces"] is None:
        # If the dataspaces array is null, initialize it.
        org_entity["dataspaces"] = list()
        org_entity["dataspaces"].append(valdation)
        result_upd = coll_org.update_one({ "_id": org_bid }, { "$set": org_entity }, session=session)
                        
    else: 
        # Remove array item if exists.
        coll_org.update_one({ "_id": org_bid }, { "$pull": { "dataspaces": {"dataspaceId": str(dataspace_id) } } }, session=session)

        # coll.update({ "_id": entity_id }, { "$push": { "dataspaces": dataspace } }, session=session)
        result_upd = coll_org.update_one({ "_id": org_bid }, { "$set": org_entity, "$addToSet": { "dataspaces": valdation }  }, session=session)
       
    print(f"Organization Update Result: {result_upd.raw_result }")
    result["organizationUpdate"] = result_upd.raw_result
            
    # Add a new Organization to the Dataspace.
    if "memberList" not in dataspace or dataspace["memberList"] is None:
        # If the organizations array is null, initialize it.
        ds_entity = dict()
        ds_entity["memberList"] = list()
        ds_entity["memberList"].append(str(organization_id))
            
        ds_upd = coll_ds.update_one({ "_id": ds_bid }, { "$set": ds_entity }, session=session)
    else:
        #Append New Organization to the "organizations".
        ds_upd = coll_ds.update_one({ "_id": ds_bid }, { "$addToSet": { "memberList": organization_id }  }, session=session)
            
    print(f"Dataspace Update Result: { ds_upd.raw_result }")
    result["databaseUpdate"] = ds_upd.raw_result

    return result
