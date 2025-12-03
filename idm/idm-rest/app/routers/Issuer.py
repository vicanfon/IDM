import os
import math
import uuid
import json

from bson.objectid import ObjectId
from fastapi import APIRouter, HTTPException
from datetime import datetime

from ..components import MongoDataAccess
from ..components.JwtSigner import JwtSigner
from ..components.IdentityHub import IdentityHub

from ..models.CredentialModels import CredentialModel, CredentialSubjectModel, MembershipModel, IssuerModel
from ..models.IssuerModels import SignModel, DataspaceCredentialModel
from ..models.VerifiableCredentialModels import MembershipCredentialModel, VerifiableCredentialModel

from ..utils.Constants import MongoCollections, VALID_RESPONSE_CODES
from ..utils.Utils import raise_html_exception # , fastapi_encode


ISSUER_DID = os.getenv("ISSUER_DID", "did:web:192.168.50.231%3A8370")
LOCAL_DID = os.getenv("LOCAL_DID", "did:web:192.168.50.231%3A7083")
MEMBERSHIP_TYPE = os.getenv("MEMBERSHIP_TYPE", "FullMember")
API_KEY = os.getenv("API_KEY", "c3VwZXItdXNlcg==.c3VwZXItc2VjcmV0LWtleQo=")
MEMBERSHIP_CREDENTIAL_ID = os.getenv("CREDENTIAL_ID", "http://org.yourdataspace.com/credentials/12345") # This is a place were we can find the DS2 Credentials.
DATASPACE_ACCESS_CREDENTIAL_ID = os.getenv("CREDENTIAL_ID", "http://org.yourdataspace.com/credentials/56789") # This is a place were we can find the DS2 Credentials.

IDENTITY_HOST = os.getenv("IDENTITY_HOST", "http://192.168.50.231:7081")
IDENTITY_API = os.getenv("IDENTITY_API", "api/identity/v1alpha")
IDENTITY_URL = F"{IDENTITY_HOST}/{IDENTITY_API}"
PRESENTATION_API = os.getenv("PRESENTATION_API", "api/presentation/v1")

IDENTITY_HEADER = {
            "Content-Type": "application/json", 
            "x-api-key": API_KEY
            }

router = APIRouter(
    prefix="/idm-api/issuer",
    tags=["Issuer"],
    # dependencies=[Depends(get_token_header)],
    responses={404: {"description": "Not found"}},
)

def print_constants():
    print(f"ISSUER_DID      = {ISSUER_DID}")
    print(f"LOCAL_DID       = {LOCAL_DID}")
    print(f"MEMBERSHIP_TYPE = {MEMBERSHIP_TYPE}")
    print(f"API_KEY         = {API_KEY}")
                              
    print(f"IDENTITY_HOST  = {IDENTITY_HOST}")
    print(f"IDENTITY_API    = {IDENTITY_API}")
    print(f"IDENTITY_URL    = {IDENTITY_URL}")
    
    print(f"IDENTITY_HEADER = {IDENTITY_HEADER}")

print_constants()

@router.get("/")
def test_auth(): 
   return dict(message=f"DS2 Issuer - Hello world!!",
               ISSUER_DID=ISSUER_DID,
               LOCAL_DID=LOCAL_DID,
               MEMBERSHIP_TYPE = MEMBERSHIP_TYPE,
               API_KEY         = API_KEY,
               IDENTITY_HOST  = IDENTITY_HOST,
               IDENTITY_API    = IDENTITY_API,
               IDENTITY_URL    = IDENTITY_URL,
               IDENTITY_HEADER = IDENTITY_HEADER)


@router.post("/credential/membership")
async def create_membership_cred(model_ui: SignModel):
    
    print("Sign Credential.")

    result = {}
    print("model_ui: ", model_ui)
    
    try:
        issuer_did = ISSUER_DID
        credential_id = MEMBERSHIP_CREDENTIAL_ID
        
        # did = model_ui.organization_did
        # if (model_ui.use_ds2_did):
        #    did = f"{LOCAL_DID}:{model_ui.organization_id}"  #"did:web:localhost%3A7083:ds2"
        did = f"{LOCAL_DID}:{model_ui.organization_name}"  #"did:web:localhost%3A7083:ds2"

        now = datetime.now()
        membership = MembershipModel(membershipType="FullMember",  # Cant it be change to DS2-PARTICIPANT?
                                     website=model_ui.website,  # Not Required
                                     contact=model_ui.email,
                                     since=now.isoformat())

        #csm = CredentialSubjectModel(id="did:web:localhost%3A7083:ds2",
        csm = CredentialSubjectModel(id=did, claims=membership)

        credential_list = list()
        credential_list.append(csm)

        issuance_date = math.floor(now.timestamp())
        #expiration_date = issuance_date + (60*60*24*365)
        expiration_date = math.floor(datetime.fromisoformat(model_ui.expiration_date).timestamp()) 
        credential = CredentialModel(id=credential_id,
                                     type=["VerifiableCredential", "MembershipCredential"],
                                     issuer=IssuerModel(id=issuer_did,additionalProperties={}),
                                     issuanceDate=issuance_date,
                                     expirationDate=expiration_date,
                                     credentialStatus=None,
                                     description="DS2 Membership Credential.",
                                     name=model_ui.fullname,
                                     credentialSubject=credential_list)

        credential_dict = credential.model_dump(by_alias=True)

        credential_dict["@context"] =  [
            "https://www.w3.org/2018/credentials/v1",
            "https://w3id.org/security/suites/jws-2020/v1",
            "https://www.w3.org/ns/did/v1",
            {
                "ds2-credentials": "https://w3id.org/ds2/credentials/",
                "membership": "ds2-credentials:membership",
                "membershipType": "ds2-credentials:membershipType",
                "website": "ds2-credentials:website",
                "contact": "ds2-credentials:contact",
                "since": "ds2-credentials:since"
            }
        ]

        vc = VerifiableCredentialModel(
            rawVc="",
            format="VC1_0_JWT",
            credential=credential
        )

        timestamp = math.floor(now.timestamp())
        # participant_did="did:web:localhost%3A7083:ds2"
        ds2_credential = MembershipCredentialModel(
            #id="40e24588-b510-41ca-966c-c1e0f57d1b14", # Create a new generated id
            id=str(uuid.uuid4()),
            participantContextId=did,  #We will use our own Identity Hub plus the Participant Name
            timestamp=timestamp,
            issuerId=issuer_did,
            holderId=did,
            state=500,
            issuancePolicy=None,
            reissuancePolicy=None,
            verifiableCredentialContainer=vc)
        
        
        signer = JwtSigner()
        identity = IdentityHub()

        result = signer.generate_jwt(credential_dict, ds2_credential, did)

        data = result.model_dump(by_alias=True)
        print("create_membership_cred: jwt credential: ", result.model_dump(by_alias=True))

        response = identity.credential_add(did, data)
        
        print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)
        
        if response.status_code in VALID_RESPONSE_CODES: # == 200 or response.status_code == 201 or response.status_code == 204:
            
            # Get the participant:
            participant = identity.participant_get(did)
            print("Issuer - Create Membership - participant: ", flush=True)
            print(f"Participant: {participant}", flush=True)
            if participant.status_code == 404 or participant.status_code == 405:
                # If the participant does not exists, Add the participant to the Identity HUB:
                response = identity.participant_add(did)
                
                if response.status_code in VALID_RESPONSE_CODES: # == 200 or response.status_code == 201 or response.status_code == 204:
                    return dict(message="Success", did=did, id=ds2_credential.credential_id)
                else:
                    raise HTTPException(status_code=response.status_code, detail=str(response.reason))
            
            #else, The participant already exists, so we do not need to add it again.
        else:
            raise HTTPException(status_code=response.status_code, detail=str(response.reason))

    except Exception as ex:
        print("Exception - ", ex, flush=True)
        raise_html_exception(ex)

    return dict(message="Success", did=did, id=ds2_credential.credential_id)
    # return result


# credential_dict["@context"] =  [
#     "https://www.w3.org/2018/credentials/v1",
#     "https://w3id.org/security/suites/jws-2020/v1",
#     "https://www.w3.org/ns/did/v1",
#     {
#         "ds2-credentials": "https://w3id.org/ds2/credentials/",
#         "membership": "ds2-credentials:membership",
#         "membershipType": "ds2-credentials:membershipType",
#         "website": "ds2-credentials:website",
#         "contact": "ds2-credentials:contact",
#         "since": "ds2-credentials:since"
#     }
# ]

@router.post("/credential/dataspace")
async def create_agreement_cred(model_ui: DataspaceCredentialModel):
    
    result = {}

    print("Sign Agreement Credential.")
    
    try:
        now = datetime.now()
        issuance_date = math.floor(now.timestamp())
        expiration_date = math.floor(datetime.fromisoformat(model_ui.expiration_date).timestamp()) 

        identity = IdentityHub()
        participant = identity.participant_get(model_ui.organization_did)

        if participant.status_code == 404 or participant.status_code == 405:
            sign_model = SignModel(organizationName=model_ui.organization_name,
                                             organizationDid= model_ui.organization_did,
                                            useDs2Did= True,  # We will use the DS2 DID.
                                            expirationDate=model_ui.expiration_date,
                                            fullname= model_ui.fullname,  # This is the Organization Name.
                                            email= model_ui.email,  # This is the Organization Email.
                                            website=model_ui.website)
            result = await create_membership_cred(sign_model)

            if result["message"] != "Success":
                return result

        issuer_did = ISSUER_DID
        credential_id = DATASPACE_ACCESS_CREDENTIAL_ID # Here we need to get the relationship id.
        
        did = model_ui.organization_did
        # if (model_ui.use_ds2_did):
        #did = f"{LOCAL_DID}:{model_ui.organization_id}"  #"did:web:localhost%3A7083:ds2"
        # did = f"{LOCAL_DID}:{model_ui.organization_name_a}"  #"did:web:localhost%3A7083:ds2"
        
        #relation = "DSA-DSB"
        #relation = f"{model_ui.organization_name_a}-{model_ui.organization_name_b}"
        relation  = f"{model_ui.dataspace_name}"

        credential = {
            "@context": [
                "https://www.w3.org/2018/credentials/v1",
                "https://w3id.org/security/suites/jws-2020/v1",
                "https://www.w3.org/ns/did/v1",
                {
                  "ds2-credentials": "https://w3id.org/ds2/credentials/",
                  "contractVersion": "ds2-credentials:contractVersion",
                  "relation": "ds2-credentials:dataspace"
                }
            ],
            "id": credential_id, # "http://org.yourdataspace.com/credentials/2347",
            "type": ["VerifiableCredential", "AgreementCredential"],
            "issuer": {  # "did:web:localhost%3A9876",
                "id": issuer_did,
                "additionalProperties": {}
            },
            "issuanceDate": issuance_date,  # "2023-08-18T00:00:00Z",
            "credentialSubject": {
                "id": did, # "did:web:localhost%3A7083:ds2",
                "contractVersion": "1.0.0",
                "dataspace": relation  # "DSA-DSB" # This is the relationship between two dataspaces or just the "other" dataspace???
            }
        }

        timestamp = math.floor(now.timestamp())
        # # participant_did="did:web:localhost%3A7083:ds2"
        
        vc_id = str(uuid.uuid4())
        vcc = {
                "format": "VC1_0_JWT",
                "rawVc": None,
                "credential": {
                    "credentialSubject": [
                        {
                            "id": did, # "did:web:localhost%3A7083",
                            "claims": {
                                "contractVersion": "1.0.0",
                                "dataspace": relation  # "DSA-DSB" # This is the relationship between two dataspacaes.
                            }
                        }
                    ],
                    "id": credential_id, # "http://org.yourdataspace.com/credentials/2347",
                    "type": ["VerifiableCredential", "AgreementCredential"],
                    "issuer": {  # "did:web:localhost%3A9876",
                        "id": issuer_did,
                        "additionalProperties": {}
                    },
                    "issuanceDate": issuance_date, # 1702339200.000000000,
                    "expirationDate": expiration_date,
                    "credentialStatus": None,
                    "description":"Dataspace Access Credential.",
                    "name":None
                }
            }

        vc = {
            "id": vc_id, # "40e24588-b510-41ca-966c-c1e0f57d1b15",
            "participantContextId": did, # "did:web:localhost%3A7083",
            "timestamp": timestamp, # 1700659822500,
            "issuerId": issuer_did, # "did:web:localhost%3A9876",
            "holderId": did,  # "did:web:localhost%3A7093",
            "state": 500,
            "issuancePolicy": None,
            "reissuancePolicy": None,
            "verifiableCredentialContainer": vcc
        }

        signer = JwtSigner()
        
        data = signer.generate_jwt_dict(credential, vc, did)

        # data = result.model_dump(by_alias=True)
        # print(data)
        
        # response = requests.post(url, headers=headers, data=json.dumps(data))
        response = identity.credential_add(did, data)
        
        if response.status_code in VALID_RESPONSE_CODES: # == 200 or response.status_code == 201 or response.status_code == 204:
            
            # Update credentials for Organization.
            coll: None

            try:
                coll = MongoDataAccess.get_db_collection(MongoCollections.ORGANIZATIONS.value)

                #now = datetime.now()
                entity_id = ObjectId(model_ui.organization_id)
        
                entity = { 
                    "credentials": {
                        "verifiableCredentialId": vc_id, 
                        "dataspaceId": model_ui.dataspace_id
                        }
                    }

                result_upd = coll.update_one({ "_id": entity_id }, { "$addToSet": entity })
                
                print(f"Update Result: {result_upd.raw_result}")

                # return {
                #     "acknowledged": result_upd.acknowledged,
                #     "matchedCount": result_upd.matched_count,
                #     "modifiedCount": result_upd.modified_count,
                #     "updatedAt": now.isoformat()
                #     }

            except Exception as ex:
                raise_html_exception(ex)
    
            finally:
                MongoDataAccess.close_connection(coll)
 
            return dict(message="Success", did=did, id=vc_id)
            
        else:

            raise HTTPException(status_code=response.status_code, detail=str(response.reason))

    except Exception as ex:
        raise_html_exception(ex)

    return result


@router.delete("/participant/remove")
async def participant_remove(did: str):
    
    identity = IdentityHub()

    print("Remove a participant by DID.")
    
    response = identity.participant_delete(did)

    print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)

    return response


@router.delete("/credential/remove")
async def credential_remove(did: str, credential_id: str):
    
    identity = IdentityHub()

    print("Remove a Participant Credential by Id.")
    
    response = identity.credential_delete(did, credential_id)

    print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)

    return response


@router.get("/credential/list")
async def credential_list(did: str):
    
    try:
        print("Get a list of Participant's credentials.")
    
        identity = IdentityHub()
        response = identity.credential_list(did)

        # if response.status_code == 200 or response.status_code == 201 or response.status_code == 204:
        #     if response.text and len(response.text) > 0:
        #         return fastapi_encode(json.loads(response.text))
        #         # print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)
        #     else:
        #         return list()
        
        return response

    except Exception as ex:
        raise_html_exception(ex)
    

# vc = 
  # "id": "40e24588-b510-41ca-966c-c1e0f57d1b15",
  # "participantContextId": "did:web:localhost%3A7083",
  # "timestamp": 1700659822500,
  # "issuerId": "did:web:localhost%3A9876",
  # "holderId": "did:web:localhost%3A7093",
  # "state": 500,
  # "issuancePolicy": null,
  # "reissuancePolicy": null,
  # "verifiableCredential": {
  #   "format": "VC1_0_JWT",
  #   "rawVc": "eyJraWQiOiJkaWQ6d2ViOmxvY2FsaG9zdCUzQTk4NzYja2V5LTEiLCJ0eXAiOiJKV1QiLCJhbGciOiJFZERTQSJ9.eyJpc3MiOiJkaWQ6d2ViOmxvY2FsaG9zdCUzQTk4NzYiLCJhdWQiOiJkaWQ6d2ViOmxvY2FsaG9zdCUzQTcwODM6YWxpY2UiLCJzdWIiOiJkaWQ6d2ViOmxvY2FsaG9zdCUzQTcwODM6YWxpY2UiLCJ2YyI6eyJAY29udGV4dCI6WyJodHRwczovL3d3dy53My5vcmcvMjAxOC9jcmVkZW50aWFscy92MSIsImh0dHBzOi8vdzNpZC5vcmcvc2VjdXJpdHkvc3VpdGVzL2p3cy0yMDIwL3YxIiwiaHR0cHM6Ly93d3cudzMub3JnL25zL2RpZC92MSIseyJtdmQtY3JlZGVudGlhbHMiOiJodHRwczovL3czaWQub3JnL212ZC9jcmVkZW50aWFscy8iLCJjb250cmFjdFZlcnNpb24iOiJtdmQtY3JlZGVudGlhbHM6Y29udHJhY3RWZXJzaW9uIiwibGV2ZWwiOiJtdmQtY3JlZGVudGlhbHM6bGV2ZWwifV0sImlkIjoiaHR0cDovL29yZy55b3VyZGF0YXNwYWNlLmNvbS9jcmVkZW50aWFscy8yMzQ3IiwidHlwZSI6WyJWZXJpZmlhYmxlQ3JlZGVudGlhbCIsImh0dHA6Ly9vcmcueW91cmRhdGFzcGFjZS5jb20jRGF0YVByb2Nlc3NvckNyZWRlbnRpYWwiXSwiaXNzdWVyIjoiZGlkOndlYjpsb2NhbGhvc3QlM0E5ODc2IiwiaXNzdWFuY2VEYXRlIjoiMjAyMy0wOC0xOFQwMDowMDowMFoiLCJjcmVkZW50aWFsU3ViamVjdCI6eyJpZCI6ImRpZDp3ZWI6bG9jYWxob3N0JTNBNzA4MyIsImNvbnRyYWN0VmVyc2lvbiI6IjEuMC4wIiwibGV2ZWwiOiJwcm9jZXNzaW5nIn19LCJpYXQiOjE3NDE2MTYwNDN9.ivIjPRwPzRPlJGZOk8gqO1bilBpqnv3KrJl0hmoRFP3oh0LV4f5iFmbpb8GeaoH-qAMrAyQV5o2d6WSPCjbGCA",
  #   "credential": {
  #     "credentialSubject": [
  #       {
  #         "claims": {
  #           "id": "did:web:localhost%3A7083",
  #           "contractVersion": "1.0.0",
  #           "level": "processing"
  #         }
  #       }
  #     ],
  #     "id": "http://org.yourdataspace.com/credentials/1235",
  #     "type": [
  #       "VerifiableCredential",
  #       "DataProcessorCredential"
  #     ],
  #     "issuer": {
  #       "id": "did:web:localhost%3A9876",
  #       "additionalProperties": {}
  #     },
  #     "issuanceDate": 1702339200.000000000,
  #     "expirationDate": null,
  #     "credentialStatus": null,
  #     "description": null,
  #     "name": null
  #   }
  # }

# credential = {
#   "@context": [
#     "https://www.w3.org/2018/credentials/v1",
#     "https://w3id.org/security/suites/jws-2020/v1",
#     "https://www.w3.org/ns/did/v1",
#     {
#       "ds2-credentials": "https://w3id.org/ds2/credentials/",
#       "contractVersion": "ds2-credentials:contractVersion",
#       "relation": "ds2-credentials:relation"
#     }
#   ],
#   "id": "http://org.yourdataspace.com/credentials/2347",
#   "type": [
#     "VerifiableCredential",
#     "http://org.yourdataspace.com#DataProcessorCredential"
#   ],
#   "issuer": "did:web:localhost%3A9876",
#   "issuanceDate": "2023-08-18T00:00:00Z",
#   "credentialSubject": {
#     "id": "did:web:localhost%3A7083",
#     "contractVersion": "1.0.0",
#     "relation": "DSA-DSB"
#   }
# }