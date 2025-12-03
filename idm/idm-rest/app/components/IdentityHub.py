import os
import json
import requests
import base64

from ..utils import Constants

IDENTITY_HOST = os.getenv("IDENTITY_HOST", "http://192.168.50.231:7081")
IDENTITY_API = os.getenv("IDENTITY_API", "api/identity/v1alpha")
IDENTITY_URL = F"{IDENTITY_HOST}/{IDENTITY_API}"

CONTROLPLANE_HOST = os.getenv("CONTROLPLANE_HOST", "http://localhost:9082")
CONTROLPLANE_API = os.getenv("CONTROLPLANE_API", "api/dsp")
CONTROLPLANE_URL = F"{CONTROLPLANE_HOST}/{CONTROLPLANE_API}"

CREDENTIALS_HOST = os.getenv("CREDENTIALS_HOST", "http://192.168.50.231:7082")
CREDENTIALS_API = os.getenv("CREDENTIALS_API", "api/credentials/v1")

API_KEY = os.getenv("API_KEY", "c3VwZXItdXNlcg==.c3VwZXItc2VjcmV0LWtleQo=")
IDENTITY_HEADER = {
            "Content-Type": "application/json", 
            "x-api-key": API_KEY
            }


class IdentityHub:

    # def __init__(self):

    
    def participant_add(self, did):
        
        b = base64.b64encode(bytes(did, Constants.UTF_8)) # bytes
        participant_64 = b.decode(Constants.ASCII)

        # url = f"http://192.168.1.72:7081/api/identity/v1alpha/participants/"
        url = f"{IDENTITY_URL}/participants"

        data = {
            "roles":[],
            "serviceEndpoints": [
                {
                    "id": "ds2-credentialservice",
                    "type": "CredentialService",
                    # "serviceEndpoint": f"{PRESENTATION_HOST}/{PRESENTATION_API}/participants/{participant_64}"
                    "serviceEndpoint": f"{IDENTITY_HOST}/{IDENTITY_API}/participants/{participant_64}/credentials"
                }
                ,{
                    "id": "ds2-dsp",
                    "type": "ProtocolEndpoint",
                    "serviceEndpoint": CONTROLPLANE_URL
                }
            ],
            "active": True,
            "participantId": did,
            "did": did,
            "key":{
                "keyId": f"{did}#key-1",
                "privateKeyAlias": f"{did}#key-1",
                "keyGeneratorParams":{ "algorithm": "EdDSA", "curve": "Ed25519" }
            }
        }

        print("URL - Participants: ", url, flush=True)
        print("Participant - Data: ", str(data), flush=True)
        response = requests.post(url, headers=IDENTITY_HEADER, data=json.dumps(data))
        # print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)
    
        return response 


    # Get the participant from Identity Hub.
    def participant_get(self, did: str):

        b = base64.b64encode(bytes(did, Constants.UTF_8)) # bytes
        participant_64 = b.decode(Constants.ASCII)

        #""/v1alpha/participants/{participantContextId}"
        url = f"{IDENTITY_URL}/participants/{participant_64}"
        
        print("URL - Participant: ", url)
            
        response = requests.get(url, headers=IDENTITY_HEADER)
        # print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)

        return response

    
    def participant_delete(self, did: str):
    
        b = base64.b64encode(bytes(did, Constants.UTF_8)) # bytes
        participant_64 = b.decode(Constants.ASCII)

        print("Remove a participant by DID.")

         #""/v1alpha/participants/{participantContextId}"
        url = f"{IDENTITY_URL}/participants/{participant_64}"
            
        response = requests.delete(url, headers=IDENTITY_HEADER)
        # print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)

        return response


    def credential_add(self, did: str, credential: str):
    
        b = base64.b64encode(bytes(did, Constants.UTF_8)) # bytes
        participant_64 = b.decode(Constants.ASCII)

        #""/v1alpha/participants/{participantContextId}"
        url = f"{IDENTITY_URL}/participants/{participant_64}/credentials"
        headers = IDENTITY_HEADER
        
        print("URL - Participant: ", url)
            
        response = requests.post(url, headers=headers, data=json.dumps(credential))
        # print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)
        
        return response
    
    
    def credential_list(self, did: str):
        b = base64.b64encode(bytes(did, Constants.UTF_8)) # bytes
        participant_64 = b.decode(Constants.ASCII)

        # url = f"http://192.168.1.72:7081/api/identity/v1alpha/participants/{participant_64}/credentials"
        url = f"{IDENTITY_URL}/participants/{participant_64}/credentials"
        
        print("URL - Credentials: ", url)

        response = requests.get(url, headers=IDENTITY_HEADER)
        # print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)

        result = []
        if response.status_code in Constants.VALID_RESPONSE_CODES:
            result = response.json()
            # result = json.loads(response.text)
            # details=json.loads(ex.error_message.decode(Constants.UTF_8)),

        return result

    
    def credential_get(self, did: str, credential: str):
        b = base64.b64encode(bytes(did, Constants.UTF_8)) # bytes
        participant_64 = b.decode(Constants.ASCII)

        # url = f"http://192.168.1.72:7081/api/identity/v1alpha/participants/{{participant_64}}/credentials/{{CREDENTIAL_ID}}
        url = f"{IDENTITY_URL}/participants/{participant_64}/credentials/{credential}"
        
        print("URL - Credential: ", url)

        response = requests.get(url, headers=IDENTITY_HEADER)
        # print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)

        return response
    

    def credential_delete(self, did: str, credential_id: str):
    
        b = base64.b64encode(bytes(did, Constants.UTF_8)) # bytes
        participant_64 = b.decode(Constants.ASCII)

        print("Remove a participant Credential by ID.")

         #""/v1alpha/participants/{participantContextId}"
        url = f"{IDENTITY_URL}/participants/{participant_64}/credentials/{credential_id}"
        
        response = requests.delete(url, headers=IDENTITY_HEADER)
        # print(f"Response Status Code: {str(response.status_code)} - {response.text}", flush=True)

        return response
        

#                                        /v1alpha/participants/{participantContextId}/credentials
# http://192.168.50.231:7081/api/identity/v1alpha/participants/ZGlkOndlYjoxOTIuMTY4LjUwLjIzMSUzQTcwODM6ZHMy/credentials
