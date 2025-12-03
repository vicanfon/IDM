import os
import json
import requests

from fastapi import APIRouter
from datetime import datetime

from ..utils.Utils import raise_html_exception

API_KEY = os.getenv("API_KEY", "c3VwZXItdXNlcg==.c3VwZXItc2VjcmV0LWtleQo=")
IDENTITY_HEADER = {
            "Content-Type": "application/json", 
            "x-api-key": API_KEY
            }

router = APIRouter(
    prefix="/idm-api/seed",
    tags=["Seed-Data"],
    # dependencies=[Depends(get_token_header)],
    responses={404: {"description": "Not found"}},
)

@router.post("/asset")
async def asset_insert(provider, asset_id, description, data_url):
    
    print("Insert Assets.")
    
    try:
        
        asset = {
            "@context": [
                "https://w3id.org/edc/connector/management/v0.0.1"
            ],
            #"@id": "asset-4",
            "@id": asset_id,
            "@type": "Asset",
            "properties": {
                #"description": "This asset requires Membership to view and negotiate."
                "description": description,
            },
            "dataAddress": {
                "@type": "DataAddress",
                "type": "HttpData",
                #"baseUrl": "https://jsonplaceholder.typicode.com/users",
                "baseUrl": data_url,
                "proxyPath": "true",
                "proxyQueryParams": "true"
            }
        }
        #http://127.0.0.1/provider-manufacturing/cp' 'http://127.0.0.1/provider-qna/cp'
        #url = "http://127.0.0.1/provider-manufacturing/cp/api/management/v3/assets"
        
        url = f"http://localhost/{provider}/cp/api/management/v3/assets"
        headers = IDENTITY_HEADER

        print("URL - Asset: ", url)
        response = requests.post(url, headers=headers, data=json.dumps(asset))
        # print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)
        
        return response

    except Exception as ex:
        raise_html_exception(ex)       


@router.post("/policy/permission")
async def policy_insert_permission(provider, policy_id, constraint):
    
    print("Insert Policy.")
    
    try:
        
        policy = {
            "@context": [
                "https://w3id.org/edc/connector/management/v0.0.1"
            ],
            "@type": "PolicyDefinition",
            #"@id": "require-dataspace-agreement",
            "@id": policy_id,
            "policy": {
                "@type": "Set",
                "permission": [
                    {
                        "action": "use",
                        "constraint": constraint
                    }
                ]
            }
        }

        #http://127.0.0.1/provider-manufacturing/cp' 'http://127.0.0.1/provider-qna/cp'
        #url = "http://127.0.0.1/provider-manufacturing/cp/api/management/v3/assets"
        
        url = f"http://127.0.0.1/{provider}/cp/api/management/v3/policydefinitions"
        headers = IDENTITY_HEADER

        print("URL - Policy Definition: ", url)
        response = requests.post(url, headers=headers, data=json.dumps(policy))
        # print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)
        
        return response

    except Exception as ex:
        raise_html_exception(ex)

        
@router.post("/policy/obligation")
async def policy_insert_obligation(provider, policy_id, constraint):
    
    print("Insert Policy.")
    
    try:
        
        policy = {
            "@context": [
                "https://w3id.org/edc/connector/management/v0.0.1"
            ],
            "@type": "PolicyDefinition",
            #"@id": "require-dataspace-agreement",
            "@id": policy_id,
            "policy": {
                "@type": "Set",
                "obligation": [
                    {
                        "action": "use",
                        "constraint": constraint
                    }
                ]
            }
        }

        #http://127.0.0.1/provider-manufacturing/cp' 'http://127.0.0.1/provider-qna/cp'
        #url = "http://127.0.0.1/provider-manufacturing/cp/api/management/v3/assets"
        
        url = f"http://127.0.0.1/{provider}/cp/api/management/v3/policydefinitions"
        headers = IDENTITY_HEADER

        print("URL - Policy Definition: ", url)
        response = requests.post(url, headers=headers, data=json.dumps(policy))
        # print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)
        
        return response

    except Exception as ex:
        raise_html_exception(ex)


@router.post("/contract-definition")
async def policy_insert(provider, contract_id, access_policy_id, contract_policy_id, asset_id):
    
    print("Insert Policy.")
    
    try:
        
        asset = {
            "@context": [
                "https://w3id.org/edc/connector/management/v0.0.1"
            ],
            #"@id": "member-and-dataprocessor-def",
            "@id": contract_id,
            "@type": "ContractDefinition",
            #"accessPolicyId": "require-membership",
            "accessPolicyId": access_policy_id,
            #"contractPolicyId": "require-dataprocessor",
            "contractPolicyId": contract_policy_id,
            "assetsSelector": {
                "@type": "Criterion",
                "operandLeft": "https://w3id.org/edc/v0.0.1/ns/id",
                "operator": "=",
                #"operandRight": "asset-1"
                "operandRight": asset_id
            }
        }

        #http://127.0.0.1/provider-manufacturing/cp' 'http://127.0.0.1/provider-qna/cp'
        
        url = f"http://127.0.0.1/{provider}/cp/api/management/v3/contractdefinitions"
        headers = IDENTITY_HEADER

        print("URL - Contract Definition: ", url)
        response = requests.post(url, headers=headers, data=json.dumps(asset))
        # print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)
        
        return response

    except Exception as ex:
        raise_html_exception(ex)

