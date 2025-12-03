from datetime import datetime
from optparse import Option
from typing import Optional, List
from pydantic import BaseModel, Field

from app.models.CredentialModels import CredentialModel

class VerifiableCredentialModel(BaseModel):
    raw_vc: str  = Field(..., alias='rawVc')  # Tobe created.
    vc_format: str  = Field(..., alias='format')  # Fixed: JWT
    credential: CredentialModel


class MembershipCredentialModel(BaseModel):
  credential_id: str = Field(..., alias='id', title="Credential Id", description="Credential Id." )   # New ID: 40e24588-b510-41ca-966c-c1e0f57d1b14
  participant_did: str = Field(..., alias='participantContextId', title="Participant DID", description="Participant Id. DID" )  # Identity Stored in DS2 IdentityHUB: "did:web:localhost%3A7083:ds2"
  timestamp: int = Field(..., title="Timestamp", description="Time when the record was created." )    # Timestamp: 1700659822500 (without nanoseconds)
  issuer_did: str = Field(..., alias='issuerId', title="Issuer DID")  # Issuer DID: "did:web:localhost%3A8370"
  holder_did: str = Field(..., alias='holderId', title="Holder DID")  # Identity Stored in DS2 IdentityHUB + name: "did:web:localhost%3A7083:ds2"
  state: int  # Fixed to 500
  issuance_policy: Optional[dict] = Field(..., alias='issuancePolicy')   # TBD
  reissuance_policy: Optional[dict] = Field(..., alias='reissuancePolicy')  # TBD
  verifiable_credential: VerifiableCredentialModel = Field(..., alias='verifiableCredentialContainer')

# {
#   "id": "40e24588-b510-41ca-966c-c1e0f57d1b14",     // New ID
#   "participantId": "did:web:localhost%3A7083:ds2",  // Identity Stored in DS2 IdentityHUB
#   "timestamp": 1700659822500,                       // Timestamp
#   "issuerId": "did:web:localhost%3A8370",           // Issuer DID
#   "holderId": "did:web:localhost%3A7083:ds2",       // Identity Stored in DS2 IdentityHUB + name
#   "state": 500,                                     // 500
#   "issuancePolicy": null,                           // TBD
#   "reissuancePolicy": null,                         // TBD
#   "verifiableCredential": {                         // 
#     "rawVc": "",                                    // Tobe created.
#     "format": "JWT",                                // Fixed
#     "credential": {
#       "credentialSubject": [                        //This is the actual Credential
#         {
#           "id": "did:web:localhost%3A7083:ds2",
#           "claims": {
#             "membershipType": "FullMember",
#             "website": "www.some-other-website.com",
#             "contact": "bar.baz@company.com",
#             "since": "2023-01-01T00:00:00Z"
#           }
#         }
#       ],
#       "id": "http://org.yourdataspace.com/credentials/2347",
#       "type": [
#         "VerifiableCredential",
#         "MembershipCredential"
#       ],
#       "issuer": {
#         "id": "did:web:localhost%3A8370",
#         "additionalProperties": {}
#       },
#       "issuanceDate": 1702339200.000000000,
#       "expirationDate": null,
#       "credentialStatus": null,
#       "description": null,
#       "name": null
#     }
#   }
# }

# {
#   "id": "string",
#   "participantContextId": "string",
#   "issuancePolicy": {
#     "@type": "SET",
#     "assignee": "string",
#     "assigner": "string",
#     "extensibleProperties": {
#       "additionalProp1": {},
#       "additionalProp2": {},
#       "additionalProp3": {}
#     },
#     "inheritsFrom": "string",
#     "obligations": [
#       {
#         "action": {
#           "constraint": {
#             "edctype": "string"
#           },
#           "includedIn": "string",
#           "type": "string"
#         },
#         "constraints": [
#           {
#             "edctype": "string"
#           }
#         ]
#       }
#     ],
#     "permissions": [
#       {
#         "action": {
#           "constraint": {
#             "edctype": "string"
#           },
#           "includedIn": "string",
#           "type": "string"
#         },
#         "constraints": [
#           {
#             "edctype": "string"
#           }
#         ],
#         "duties": [
#           {
#             "action": {
#               "constraint": {
#                 "edctype": "string"
#               },
#               "includedIn": "string",
#               "type": "string"
#             },
#             "constraints": [
#               {
#                 "edctype": "string"
#               }
#             ]
#           }
#         ]
#       }
#     ],
#     "profiles": [
#       "string"
#     ],
#     "prohibitions": [
#       {
#         "action": {
#           "constraint": {
#             "edctype": "string"
#           },
#           "includedIn": "string",
#           "type": "string"
#         },
#         "constraints": [
#           {
#             "edctype": "string"
#           }
#         ],
#         "remedies": [
#           {
#             "action": {
#               "constraint": {
#                 "edctype": "string"
#               },
#               "includedIn": "string",
#               "type": "string"
#             },
#             "constraints": [
#               {
#                 "edctype": "string"
#               }
#             ]
#           }
#         ]
#       }
#     ],
#     "target": "string"
#   },
#   "reissuancePolicy": {
#     "@type": "SET",
#     "assignee": "string",
#     "assigner": "string",
#     "extensibleProperties": {
#       "additionalProp1": {},
#       "additionalProp2": {},
#       "additionalProp3": {}
#     },
#     "inheritsFrom": "string",
#     "obligations": [
#       {
#         "action": {
#           "constraint": {
#             "edctype": "string"
#           },
#           "includedIn": "string",
#           "type": "string"
#         },
#         "constraints": [
#           {
#             "edctype": "string"
#           }
#         ]
#       }
#     ],
#     "permissions": [
#       {
#         "action": {
#           "constraint": {
#             "edctype": "string"
#           },
#           "includedIn": "string",
#           "type": "string"
#         },
#         "constraints": [
#           {
#             "edctype": "string"
#           }
#         ],
#         "duties": [
#           {
#             "action": {
#               "constraint": {
#                 "edctype": "string"
#               },
#               "includedIn": "string",
#               "type": "string"
#             },
#             "constraints": [
#               {
#                 "edctype": "string"
#               }
#             ]
#           }
#         ]
#       }
#     ],
#     "profiles": [
#       "string"
#     ],
#     "prohibitions": [
#       {
#         "action": {
#           "constraint": {
#             "edctype": "string"
#           },
#           "includedIn": "string",
#           "type": "string"
#         },
#         "constraints": [
#           {
#             "edctype": "string"
#           }
#         ],
#         "remedies": [
#           {
#             "action": {
#               "constraint": {
#                 "edctype": "string"
#               },
#               "includedIn": "string",
#               "type": "string"
#             },
#             "constraints": [
#               {
#                 "edctype": "string"
#               }
#             ]
#           }
#         ]
#       }
#     ],
#     "target": "string"
#   },
#   "verifiableCredentialContainer": {
#     "format": "JSON_LD",
#     "rawVc": "string",
#     "credential": {
#       "id": "string",
#       "credentialSchema": [
#         {
#           "id": "string",
#           "type": "string"
#         }
#       ],
#       "credentialStatus": [
#         {
#           "additionalProperties": {
#             "additionalProp1": {},
#             "additionalProp2": {},
#             "additionalProp3": {}
#           },
#           "id": "string",
#           "type": "string"
#         }
#       ],
#       "credentialSubject": [
#         {
#           "id": "string"
#         }
#       ],
#       "dataModelVersion": "V_1_1",
#       "description": "string",
#       "expirationDate": "2025-03-11T21:22:07.535Z",
#       "issuanceDate": "2025-03-11T21:22:07.535Z",
#       "issuer": {
#         "additionalProperties": {
#           "additionalProp1": {},
#           "additionalProp2": {},
#           "additionalProp3": {}
#         },
#         "id": "string"
#       },
#       "name": "string",
#       "type": ["string"]
#     }    
#   }
# }