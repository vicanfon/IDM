import os
from typing import final
import requests
import urllib.parse

from bson.objectid import ObjectId
from fastapi import APIRouter, HTTPException, Path

from ..models.IssuerModels import RemoveCredentialModel

from ..components import MongoDataAccess
from ..components.IdentityHub import IdentityHub

from ..utils.Constants import MongoCollections
from ..utils.Utils import raise_html_exception


router = APIRouter(
    prefix="/idm-api/participants",
    tags=["Participants"],
    responses={404: {"description": "Not found"}},
)

X_API_KEY = { "X-Api-Key": "c3VwZXItdXNlcg==.c3VwZXItc2VjcmV0LWtleQo=" }

IDENTITY_HOST = os.getenv("IDENTITY_HOST", "http://192.168.1.72:7081")
IDENTITY_API = os.getenv("IDENTITY_API", "api/identity/v1alpha")
IDENTITY_URL = F"{IDENTITY_HOST}/{IDENTITY_API}"


@router.get("/list")
async def get_participants():
    """
    Proxy endpoint to fetch participants data from the identity API.
    This avoids CORS issues when calling directly from the frontend.
    """
    try:
        response = requests.get(
            #"http://host.docker.internal/consumer/cs/api/identity/v1alpha/participants",
            f"{IDENTITY_URL}/participants",
            # headers={ "X-Api-Key": "c3VwZXItdXNlcg==.c3VwZXItc2VjcmV0LWtleQo=" }
            headers=X_API_KEY
        )
        print(response, flush=True)
        if response.status_code in [200, 201, 204]:
            if response.text and len(response.text) > 0:
                return response.json()
                # print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)
            else:
                return list()
        
        # Check if the request was successful
        response.raise_for_status()
        
        # Return the JSON response from the API
        return response.json()
    except requests.RequestException as e:
        # Log the error for debugging
        print(f"Error calling participants API: {str(e)}")
        
        # Return an appropriate error response
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch participants data from the identity API"
        )


@router.post("/credential-definitions/{participant_did}")
async def get_credential_definitions(participant_did):
    """
    Proxy endpoint to fetch credential definitions from the issuer API.
    This avoids CORS issues when calling directly from the frontend.
    Uses POST with an empty object in the body as specified by the API.
    """
    try:
        
        participant_64 = urllib.parse.unquote(participant_did)
        url = f"{IDENTITY_URL}/{participant_64}/credentials",
        print(url)
        response = requests.get(
            #"http://host.docker.internal/issuer/ad/api/admin/v1alpha/participants/ZGlkOndlYjpsb2NhbGhvc3QlM0ExMDEwMA==/credentialdefinitions/query",
            #f"{IDENTITY_URL}/{participant_64}/credentialdefinitions/query",
            f"{IDENTITY_URL}/participants/{participant_64}/credentials",
            # headers={ "X-Api-Key": "c3VwZXItdXNlcg==.c3VwZXItc2VjcmV0LWtleQo=" }
            headers=X_API_KEY
        )
        
        # Check if the request was successful
        response.raise_for_status()
        
        # Return the JSON response from the API
        return response.json()
    except requests.RequestException as e:
        # Log the error for debugging
        print(f"Error calling credential definitions API: {str(e)}")
        
        # Return an appropriate error response
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch credential definitions from the issuer API"
        )


@router.get("/{participant_id}/credentials")
async def list_participant_credentials(participant_id: str):
    """
    Proxy endpoint to fetch credentials for a specific participant from the identity API.
    This avoids CORS issues when calling directly from the frontend.
    """
    try:
        response = requests.get(
            #f"http://host.docker.internal/consumer/cs/api/identity/v1alpha/participants/{participant_id}/credentials",
            f"{IDENTITY_URL}/participants/{participant_id}/credentials",
            # headers={ "X-Api-Key": "c3VwZXItdXNlcg==.c3VwZXItc2VjcmV0LWtleQo=" }
            headers=X_API_KEY
        )
        
        # Check if the request was successful
        response.raise_for_status()
        
        # Return the JSON response from the API
        return response.json()
    except requests.RequestException as e:
        # Log the error for debugging
        print(f"Error calling participant credentials API: {str(e)}")
        
        # Return an appropriate error response
        raise HTTPException(
            status_code=500,
            detail=f"Failed to fetch credentials for participant {participant_id}"
        )


@router.get("/{participant_id}/credential/{credential_id}")
async def get_participant_credential(participant_id: str, credential_id: str):
    """
    Proxy endpoint to fetch credentials for a specific participant from the identity API.
    This avoids CORS issues when calling directly from the frontend.
    """
    try:
        response = requests.get(
            #f"http://host.docker.internal/consumer/cs/api/identity/v1alpha/participants/{PARTICIPANT_ID}/credentials/{credential_id}",
            f"{IDENTITY_URL}/participants/{participant_id}/credentials/{credential_id}",
            # headers={ "X-Api-Key": "c3VwZXItdXNlcg==.c3VwZXItc2VjcmV0LWtleQo=" }
            headers=X_API_KEY
        )
        
        # Check if the request was successful
        response.raise_for_status()
        
        # Return the JSON response from the API
        return response.json()

    except requests.RequestException as e:
        # Log the error for debugging
        print(f"Error calling participant credentials API: {str(e)}")
        
        # Return an appropriate error response
        raise HTTPException(
            status_code=500,
            detail=f"Failed to fetch credential {credential_id} for participant {participant_id}"
        )


@router.post("/credential/remove")
async def delete_participant_credential(model: RemoveCredentialModel):
    """
    Proxy endpoint to fetch credentials for a specific participant from the identity API.
    This avoids CORS issues when calling directly from the frontend.
    """
    # Update credentials for Organization.
    coll: None
    result = {}
    try:
        coll = MongoDataAccess.get_db_collection(MongoCollections.ORGANIZATIONS.value)

        identity = IdentityHub()

        print("Remove a Participant Credential by Id.")
    
        response = identity.credential_delete(model.participant_did, model.credential_id)

        result = { "statusCode": response.status_code, "text": response.text }

        print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)

        if response.status_code in [200, 201, 204, 404]:
            
            entity_id = ObjectId(model.organization_id)
            
            entity = { 
                "credentials": {
                    "verifiableCredentialId": model.credential_id,
                    "dataspaceId": model.dataspace_id
                    }
                }
            result_upd = coll.update_one({ "_id": entity_id }, { "$pull": entity })
            #  update_command["$pull"] = { "maintenanceLog": {"maintenanceId": maint.maintenance_id} }
            print(f"Update Result: {result_upd.raw_result}")

        else:
            # Check if the request was successful
            response.raise_for_status()

        # Return the JSON response from the API
        return result
    
    except requests.RequestException as e:
        # Log the error for debugging
        print(f"Error calling participant credentials API: {str(e)}")
        
        # Return an appropriate error response
        raise HTTPException(
            status_code=500,
            detail=f"Failed to delete credential {model.credential_id} for participant {model.participant_did}"
        )
    finally:
        MongoDataAccess.close_connection(coll)

        
@router.get("/add/{did}")
async def add_participant(did: str = Path(..., description="Participant DID.")):
    """
    Proxy endpoint to fetch participants data from the identity API.
    This avoids CORS issues when calling directly from the frontend.
    """
    try:
        
        identity = IdentityHub()

        print("Adding participant.")
    
        response = identity.participant_add(did)

        print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)

        return response.text

    except Exception as ex:
        raise_html_exception(ex)
    