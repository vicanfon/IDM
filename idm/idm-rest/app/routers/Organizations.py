import os
import requests

from http import HTTPStatus
from typing import List, Optional
from fastapi import APIRouter, Body, HTTPException
from keycloak import KeycloakOpenID
from datetime import datetime

from bson.objectid import ObjectId

from ..components import MongoDataAccess
from ..components.ValidateDID import validate_did, GetDidJson, ValidateCredential

from ..utils.Constants import MongoCollections, DataspaceValidationMethods, VALID_RESPONSE_CODES
from ..utils.Utils import raise_html_exception, handle_exception


COLLECTION_NAME = MongoCollections.ORGANIZATIONS.value
print("COLLECTION_NAME - ", COLLECTION_NAME)
LOCAL_DID = os.getenv("LOCAL_DID", "did:web:192.168.50.231%3A7083")

API_KEY = os.getenv("API_KEY", "c3VwZXItdXNlcg==.c3VwZXItc2VjcmV0LWtleQo=")
IDENTITY_HEADER = {
            "Content-Type": "application/json", 
            "x-api-key": API_KEY
            }


router = APIRouter(
    prefix="/idm-api/organizations",
    tags=["Organizations"],
    responses={404: {"description": "Not found"}},
)


@router.get("/")
def test(): 
   return dict(message=f"Dataspace - Hello world!!")


@router.get("/get/{entity_id}")
async def get_entity(entity_id: str):
    
    coll = None
    
    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        print(entity_id)
        found = coll.find_one({"_id": ObjectId(entity_id)})

        if found:
            found["id"] = str(found["_id"])
            del found["_id"]
        
        return found

    except Exception as ex:
        raise_html_exception(ex)
    
    finally:
        MongoDataAccess.close_connection(coll)


@router.get("/find/dataspace/{dataspace_id}")
async def find_by_dataspace(dataspace_id: str):
    result: List[dict]
    result = list()

    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        # print(mfg_model)
        found = coll.find({"dataspaceId": dataspace_id })
    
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


@router.get("/list")
async def list_entities():
    result = list()
    coll = None

    try: 
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        found = coll.find()
        # print(found)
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
async def get_entities_by_id(entity_list: List[str]= Body(..., alias='organizationList')):  # , access_token: str = Depends(get_lazy_token)):
    result = list()
    coll = None

    try: 
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        # print(mfg_model)
        # found = coll.find({"role": role, "phase": phase})
        ids = [ObjectId(org_id) for org_id in entity_list]
        found = coll.find({"_id": {"$in": ids }})
        # print(found)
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
                            = Body(..., title="An Organization model.",
                                   description="An Organization model to save into the database.")):
    
    print("entity_save: Begin")
    
    try:
        db = MongoDataAccess.get_db()
        coll = db[COLLECTION_NAME]

        now = datetime.now()
        entity["createdBy"] = entity["updatedBy"]
        entity["createdAt"] = now
        entity["updatedAt"] = now
        
        entity["did"] = f"{LOCAL_DID}:{entity["name"]}"  #"did:web:localhost%3A7083:ds2"

        result = {}
        with db.client.start_session() as session:
                # Start transaction
            with session.start_transaction():
                result_ins = coll.insert_one(entity)

                result = {
                    "acknowledged": result_ins.acknowledged,
                    "insertedId": str(result_ins.inserted_id),
                    "did": entity["did"],
                    "updatedAt": now.isoformat()
                    }

                print(f"Update Result: {result}")
        
                # Update User company Id
                coll_user = db[MongoCollections.USERS.value]
                coll_user.update_one({"username": entity["updatedBy"] }, { "$set": { "organizationId": str(result_ins.inserted_id) } })
                
                session.commit_transaction()

        return result

    except Exception as ex:
        
        raise_html_exception(ex)

    finally:
        MongoDataAccess.close_db(db)


@router.post("/update")  # , response_model=List[InputParamModel])
async def update_entity(entity: dict
                            = Body(..., title="An Organization model.",
                                   description="A Organization model to update into the database.")):
    
    print("entity_save: Begin")
    coll: None

    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        now = datetime.now()
        entity["updatedAt"] = now

        entity_id = ObjectId(entity["id"])
        del entity["id"]
        
        result_upd = coll.update_one({ "_id": entity_id }, { "$set": entity })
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


@router.get("/validate-did/{organization_id}")
async def validate_did(organization_id: str):
    
    result = {"valid": False}
    coll = None
    
    try:
        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)

        print("organization_id:", organization_id)
        found = coll.find_one({"_id": ObjectId(organization_id)})
        
        if found:
            print(found)
            organization = {k: v for k, v in found.items()}
            print(organization["did"])
            result = validate_did(organization["did"])
        else:
            result["message"] = "Organization not found"

        return result

    except Exception as ex:
        raise_html_exception(ex)

    finally:
        MongoDataAccess.close_connection(coll)


@router.post("/validate/daps")
async def validate_daps(dataspace_id: str = Body(..., alias="dataspaceId"), 
                        organization_id: str = Body(..., alias="organizationId"), 
                        daps_token: str = Body(..., alias="dapsToken"),
                        updated_by: str = Body(..., alias="updatedBy")):  # OganizationModel and 
    # Here we need to validate the Auhentication Methods.

    print("validate_daps: Begin", flush=True)
    # print("dataspaceId:", dataspace_id, flush=True)
    # print("organizationId:", organization_id, flush=True)
    # print("updatedBy:", updated_by, flush=True)
    # print("dapsToken:", daps_token, flush=True)

    db = None
    
    try:
        db = MongoDataAccess.get_db()
        
        coll_ds = db[MongoCollections.DATASPACES.value]

        dataspace = coll_ds.find_one({"_id": ObjectId(dataspace_id)})

        if dataspace and "validationMethod" in dataspace and "validationMethod" in dataspace["validationMethod"] \
            and dataspace["validationMethod"]["validationMethod"] == DataspaceValidationMethods.DAPS.value :
            
            #RESP="$(curl --cacert "$CABUNDLE" -sk -X POST "$TOKEN_EP" \
                #-H 'content-type: application/x-www-form-urlencoded' \
                #--data-urlencode grant_type=client_credentials \
                #--data-urlencode client_assertion_type=urn:ietf:params:oauth:client-assertion-type:jwt-bearer \
                #--data-urlencode client_assertion="$ASSERTION" \
                #--data-urlencode scope="$SCOPE")"

            print("DAPS validation")
            # Here we need to validate the DAPS token.
            url = dataspace["validationMethod"]["validationData"]["dapsIssuer"]
            # For now, we just return the entity.

            data = {
                "grant_type": "client_credentials",
                "client_assertion_type": "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
                "client_assertion": daps_token,
                "scope": "idsc:IDS_CONNECTOR_ATTRIBUTES_ALL"
            }
            headers = {
                'Cache-Control': 'no-cache',  # Request fresh data, validating with the origin server
                'Pragma': 'no-cache',          # For backward compatibility with HTTP/1.0 caches
                'content-type': 'application/x-www-form-urlencoded'
                }
            print("URL - Participants: ", url)
            
            ca_bundle_path = "/code/app/assets/ca-chain.crt"
            if not os.path.isfile(ca_bundle_path):
                raise_html_exception(HTTPException(
                    status_code=500,
                    detail=f"CA bundle file not found at path: {ca_bundle_path}"
                ))

            # response = requests.get(url, data=json.dumps(data), headers=headers, verify=False)
            response = requests.post(url, data=data, headers=headers, verify=ca_bundle_path)
            
            print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)
            
            result = {
                "status_code": response.status_code, 
                "content": response.content,
                "text": response.text
                }

            if response.status_code in VALID_RESPONSE_CODES:
                with db.client.start_session() as session:
                    # Start transaction
                    with session.start_transaction():
                        # Update the organization with validation success.
                        result_link = MongoDataAccess.link_dataspace_organization(db, session, dataspace_id, organization_id, DataspaceValidationMethods.DAPS.value, updated_by, "DATASPACE-VALIDATION-METHOD")
                        
                        print(f"Link Organization to Dataspace Result: { result_link }")

                        session.commit_transaction()
                
            return result

        else:  
            raise_html_exception(HTTPException(
                status_code=404,
                detail="Dataspace not found or invalid validation method."
            ))

    except Exception as ex:
        raise_html_exception(ex)
    
    finally:
        MongoDataAccess.close_db(db)


@router.post("/save")  # , response_model=List[InputParamModel])
async def save_entity(entity: dict
                            = Body(..., title="An Organization model.",
                                   description="An Organization model to save into the database.")):
    
    print("entity_save: Begin")
    
    try:
        db = MongoDataAccess.get_db()
        coll = db[COLLECTION_NAME]

        now = datetime.now()
        entity["updatedAt"] = now
        entity_id = None

        if "id" not in entity or entity["id"] is None or len(entity["id"]) < 1:
            entity["createdAt"] = now
            entity["createdBy"] = entity["updatedBy"] 
            entity["did"] = f"{LOCAL_DID}:{entity["name"]}"  #"did:web:localhost%3A7083:ds2"
        else:
            entity_id = ObjectId(entity["id"]) 
            
        if "id" in entity:
            del entity["id"]

        if entity_id and len(str(entity_id)) > 1:
            
            entity["_id"] = entity_id

            result_upd = coll.update_one({ "_id": entity_id }, { "$set": entity })
            
            result = {
                "acknowledged": result_upd.acknowledged,
                "matchedCount": result_upd.matched_count,
                "modifiedCount": result_upd.modified_count,
                "updatedAt": now.isoformat()
                }
            print(f"Update Result: {result}")
            
        else:
            entity_id = ObjectId()

            with db.client.start_session() as session:
                # Start transaction
                with session.start_transaction():
                    
                    result_ins = coll.insert_one(entity, session=session)

                    result = {
                        "acknowledged": result_ins.acknowledged,
                        "insertedId": str(result_ins.inserted_id),
                        "did": entity["did"],
                        "updatedAt": now.isoformat()
                        }

                    print(f"Insert Result: {result}")

                    # Update User company Id
                    coll_user = db[MongoCollections.USERS.value]
                    coll_user.update_one({"username": entity["updatedBy"] }, { "$set": { "organizationId": str(result_ins.inserted_id) } },
                                         session=session)
                    
                    session.commit_transaction()

        print("entity_save: end")
        
        return result

    except Exception as ex:
        raise_html_exception(ex)

    finally:
        MongoDataAccess.close_db(db)
        

# @router.post("/validate/keycloak")
# async def validate_keycloak(dataspace_id: str = Body(..., alias="dataspaceId"), 
#                         organization_id: str = Body(..., alias="organizationId"), 
#                         keycloak_user: str = Body(..., alias="keycloakUser"),
#                         keycloak_password: str = Body(..., alias="keycloakPassword"),
#                         updated_by: str = Body(..., alias="updatedBy")):  # OganizationModel and 
#     # Here we need to validate the Auhentication Methods.

#     print("validate_keycloak: Begin", flush=True)
#     print("dataspace_id:", dataspace_id, flush=True)
#     print("organization_id:", organization_id, flush=True)
#     print("keycloak_user:", keycloak_user, flush=True)
#     print("keycloak_password:", keycloak_password, flush=True)
#     print("updated_by:", updated_by, flush=True)

#     db = None

#     try:
#         db = MongoDataAccess.get_db()
        
#         dataspace_coll = db[MongoCollections.DATASPACES.value]
        
#         dataspace = dataspace_coll.find_one({"_id": ObjectId(dataspace_id)})

#         if dataspace and "validationMethod" in dataspace and "validationMethod" in dataspace["validationMethod"] \
#             and dataspace["validationMethod"]["validationMethod"] == DataspaceValidationMethods.KEYCLOAK.value:
            
#             print("keycloak validation")
#             # Here we need to validate the DAPS token.
#             validation_data = dataspace["validationMethod"]["validationData"]
#             url = validation_data["keycloakUrl"]
#             realm = validation_data["keycloakRealm"]
#             client_id = validation_data["keycloakClientId"]
            
#             print("url:", url, flush=True)
#             print("realm:", realm, flush=True)
#             print("client_id:", client_id, flush=True)
#             print("validation_data:", keycloak_password, flush=True)

#             # Configure client
#             # For versions older than 18 /auth/ must be added at the end of the server_url.
#             keycloak_openid = KeycloakOpenID(server_url=url,
#                                             client_id=client_id,
#                                             realm_name=realm)
            
#             # print(f"token: {str(keycloak_openid)}")
#             # print(f"token: {str(keycloak_openid.well_known())}")
#             # print(f"Auth Object: {str(keycloak_openid.token)}")
#             token = keycloak_openid.token(keycloak_user, keycloak_password, grant_type='password')
#             #return { "message": "You are authenticated.", "token": token }
            
#             # print(f"Keycloak Token: {str(token)}", flush=True)
            
#             result = { "token": token, "sucess": True }

#             # Update the organization with validation success.
#             coll = db[COLLECTION_NAME]
                    
#             now = datetime.now()
#             entity = { 
#                 "validated": True,
#                 "validationDate": now,
#                 "validationMethod": DataspaceValidationMethods.KEYCLOAK.value,
#                 "updatedAt": now,
#                 "updatedBy": updated_by
#                 }

#             entity_id = ObjectId(organization_id)
        
#             result_upd = coll.update_one({ "_id": entity_id }, { "$set": entity })
#             print(f"Update Result: {result_upd.raw_result}")

#             return result

#         else:  
#             raise_html_exception(HTTPException(
#                 status_code=404,
#                 detail="Dataspace not found or invalid validation method."
#             ))

#     except Exception as ex:
#         handle_exception(ex)
    
#     finally:
#         MongoDataAccess.close_db(db)


@router.post("/validate/keycloak")
async def validate_keycloak(dataspace_id: str = Body(..., alias="dataspaceId"), 
                        organization_id: str = Body(..., alias="organizationId"), 
                        keycloak_token: str = Body(..., alias="keycloakToken"),
                        keycloak_refresh_token: str = Body(..., alias="keycloakRefreshToken"),
                        updated_by: str = Body(..., alias="updatedBy")):  # OganizationModel and 
    # Here we need to validate the Auhentication Methods.

    print("validate_keycloak: Begin", flush=True)
    print("dataspace_id:", dataspace_id, flush=True)
    print("organization_id:", organization_id, flush=True)
    print("keycloak_token:", keycloak_token, flush=True)
    print("keycloak_refresh_token:", keycloak_refresh_token, flush=True)
    print("updated_by:", updated_by, flush=True)

    db = None

    try:
        db = MongoDataAccess.get_db()
        
        coll_ds = db[MongoCollections.DATASPACES.value]
        
        dataspace = coll_ds.find_one({"_id": ObjectId(dataspace_id)})

        if dataspace and "validationMethod" in dataspace and "validationMethod" in dataspace["validationMethod"] \
            and dataspace["validationMethod"]["validationMethod"] == DataspaceValidationMethods.KEYCLOAK.value:
            
            print("keycloak validation")

            # Here we need to validate the Keycloak token.
            validation_data = dataspace["validationMethod"]["validationData"]
            url = validation_data["keycloakUrl"]
            realm = validation_data["keycloakRealm"]
            client_id = validation_data["keycloakClientId"]
            
            # print("url:", url, flush=True)
            # print("realm:", realm, flush=True)
            # print("client_id:", client_id, flush=True)

            # Configure client
            # For versions older than 18 /auth/ must be added at the end of the server_url.
            keycloak_openid = KeycloakOpenID(server_url=url,
                                            client_id=client_id,
                                            realm_name=realm)
            
            # print(f"token: {str(keycloak_openid.token)}")
            # print(f"well_known: {str(keycloak_openid.well_known())}")
            token = keycloak_openid.refresh_token(keycloak_refresh_token, grant_type='refresh_token') 
            # print(f"Keycloak Token: {str(token)}", flush=True)

            result = { "token": token, "sucess": True, "message": "You are authenticated." }

            with db.client.start_session() as session:
                # Start transaction
                with session.start_transaction():
                    # Update the organization with validation success.
                    result_link = MongoDataAccess.link_dataspace_organization(db, session, dataspace_id, organization_id, DataspaceValidationMethods.KEYCLOAK.value, updated_by, "DATASPACE-VALIDATION-METHOD")

                    print(f"Link Organization to Dataspace Result: { result_link }")

                    session.commit_transaction()

            return result 

        else:  
            raise_html_exception(HTTPException(
                status_code=404,
                detail="Dataspace not found or invalid validation method."
            ))

    except Exception as ex:
        handle_exception(ex)
    
    finally:
        MongoDataAccess.close_db(db)


@router.post("/validate/azure")
async def validate_azure(dataspace_id: str = Body(..., alias="dataspaceId"), 
                        organization_id: str = Body(..., alias="organizationId"), 
                        azure_token: str = Body(..., alias="azureToken"),
                        updated_by: str = Body(..., alias="updatedBy")):  # OganizationModel and 
    # Here we need to validate the Auhentication Methods.

    print("validate_azure: Begin", flush=True)
    print("dataspace_id:", dataspace_id, flush=True)
    print("organization_id:", organization_id, flush=True)
    print("azure_token:", azure_token, flush=True)
    print("updated_by:", updated_by, flush=True)

    db = None

    try:
        db = MongoDataAccess.get_db()
        
        dataspace_coll = db[MongoCollections.DATASPACES.value]
        
        dataspace = dataspace_coll.find_one({"_id": ObjectId(dataspace_id)})

        if dataspace and "validationMethod" in dataspace and "validationMethod" in dataspace["validationMethod"] \
            and dataspace["validationMethod"]["validationMethod"] == DataspaceValidationMethods.KEYCLOAK.value:
            
            print("Azure validation")

            # Here we need to validate the Azure token.
            validation_data = dataspace["validationMethod"]["validationData"]
            api_id = validation_data["azureApiId"]
            flow_name = validation_data["azureFlowName"]
            client_id = validation_data["azureClienId"]
           
            print("Client ID:",      client_id, flush=True)
            print("API ID:",         api_id, flush=True)
            print("User flow name:", flow_name, flush=True)
            
            # TODO: Validate Azure token here...
            # Configure client
            validated_token = "123"
            
            result = { "token": validated_token, "sucess": True, "message": "You are authenticated." }

            # Update the organization with validation success.
            coll = db[COLLECTION_NAME]
                    
            now = datetime.now()
            entity = { 
                "validated": True,
                "validationDate": now,
                "validationMethod": DataspaceValidationMethods.AZURE_AD_B2C.value,
                "updatedAt": now,
                "updatedBy": updated_by
                }

            entity_id = ObjectId(organization_id)
        
            result_upd = coll.update_one({ "_id": entity_id }, { "$set": entity })
            print(f"Update Result: {result_upd.raw_result}")

            return result

        else:
            raise_html_exception(HTTPException(
                status_code=404,
                detail="Dataspace not found or validation method not configured."
            ))
    except Exception as ex:
      handle_exception(ex)
    
    finally:
        MongoDataAccess.close_db(db)


@router.post("/validate/did")
async def validate_organization(dataspace_id: str = Body(..., alias="dataspaceId"), 
                                organization_id: str = Body(..., alias="organizationId"),
                                org_did: str = Body(..., alias="didOrganization"),
                                updated_by: str = Body(..., alias="updatedBy")):  # OganizationModel and 
    # Here we need to validate the Auhentication Methods.

    print("validate_did: Begin", flush=True)
    print("organization_id:", organization_id, flush=True)
    print("dataspace_id:", dataspace_id, flush=True)
    print("did:", org_did, flush=True)
    print("updated_by:", updated_by, flush=True)

    db = None

    try:
        db = MongoDataAccess.get_db()
        
        dataspace_coll = db[MongoCollections.DATASPACES.value]
        
        dataspace = dataspace_coll.find_one({"_id": ObjectId(dataspace_id)})

        if not (dataspace and "validationMethod" in dataspace and "validationMethod" in dataspace["validationMethod"] \
            and dataspace["validationMethod"]["validationMethod"] == DataspaceValidationMethods.DID.value):
            
            raise_html_exception(HTTPException(
                status_code=HTTPStatus.NOT_FOUND.value,
                detail="Dataspace not found or validation method not configured."
            ))

        print("Start with DID validation...", flush=True)

        # Get the dataspace DID from the database.
        validation_data = dataspace["validationMethod"]["validationData"]
        
        dataspace_did = validation_data["did"]
            
        print("Dataspace DID:", dataspace_did, flush=True)
            
        # Get did.json.
        got_did = GetDidJson(org_did)
        print(f"got_did: {got_did}", flush=True)

        if got_did["valid"] != True:
            raise_html_exception(HTTPException(
                status_code=got_did["statusCode"],
                detail=got_did["detail"]
            ))

        print(f"got_did: {got_did}", flush=True)
        did_json = got_did["json"]

        # Get Credentials.
        service = next((s for s in did_json["service"] if s['type'].lower() == 'CredentialService'.lower()), None)
        print(f"service: {service}", flush=True)
        if not service:
            raise_html_exception(HTTPException(
                status_code=HTTPStatus.NOT_FOUND.value,
                detail=f"Dataspace DID document does not contain CredentialService."
            ))

        cred_response = requests.get(service["serviceEndpoint"], headers=IDENTITY_HEADER) # Add headers to get credentials
        cred_response.raise_for_status()

        print("Credential response:", cred_response.status_code, flush=True)
        credentials = cred_response.json()
        # Find a Membership Credential and validate:
        # - Issuer: Must be equal to dataspace DID.
        # - participantContextId: Must be equal to Organization DID.
        # - credentialSubject: Must contain organization DID.
        
        # print("Credentials:", credentials, flush=True)

        credential = next((c for c in credentials \
            if c["issuerId"] == dataspace_did and \
            c["participantContextId"] == org_did and \
            "verifiableCredential" in c and "credential" in c["verifiableCredential"] and \
            "MembershipCredential" in c ["verifiableCredential"]["credential"]["type"]), None)

        # print("Credential:", credential, flush=True)
        if credential is None:
            raise_html_exception(HTTPException(
                status_code=HTTPStatus.NOT_FOUND.value,
                detail=f"Membership Credential not found for Organization DID: {org_did} in Dataspace: {dataspace_did}"
            ))
            
        # Now we have the credential, we can validate it.

        # Get issuer public key from DID document to validate credential signature. # Get Issuer did.json.
        got_did = GetDidJson(dataspace_did)
        
        if got_did["valid"] != True:
            raise_html_exception(HTTPException(
                status_code=got_did["statusCode"],
                detail=got_did["detail"],
            ))

        issuer_json = got_did["json"]
        print("got issuer did:", got_did, flush=True)

        vm = next((v for v in issuer_json["verificationMethod"] if v['controller'] == dataspace_did), None)
        
        if vm is None:
            raise_html_exception(HTTPException(
                status_code=HTTPStatus.NOT_FOUND.value,
                detail=f"Issuer DID document does not contain verification method for DID: {dataspace_did}"
            ))

        print("verificationMethod:", vm, flush=True)
        print("verifiableCredential:", credential["verifiableCredential"], flush=True)

        result = ValidateCredential(vm["publicKeyJwk"], credential["verifiableCredential"]["rawVc"])
        if "valid" not in result or result["valid"] != True:
            raise_html_exception(HTTPException(
                status_code=HTTPStatus.UNAUTHORIZED.value,
                detail=f"Membership Credential signature is INVALID for Organization DID: {org_did} in Dataspace: {dataspace_did}"
            ))
        
        result = {
            "status_code": HTTPStatus.OK.value,
            "text": f"Membership Credential signature is valid for Organization DID: {org_did} in Dataspace: {dataspace_did}"
            }

        with db.client.start_session() as session:
            # Start transaction
            with session.start_transaction():
                # we need to update the DID with the DID provided.
                org_coll = db[MongoCollections.ORGANIZATIONS.value]
        
                org_coll.update_many({"_id": ObjectId(organization_id)}, {'$set':{"did": org_did}}, session=session)

                # Update the organization with validation success.
                result_link = MongoDataAccess.link_dataspace_organization(db, session, dataspace_id, organization_id, DataspaceValidationMethods.DAPS.value, updated_by, "DATASPACE-VALIDATION-METHOD")
                        
                print(f"Link Organization to Dataspace Result: { result_link }")

                session.commit_transaction()
                
        return result

    except Exception as ex:
      handle_exception(ex)
    
    finally:
        MongoDataAccess.close_db(db)

