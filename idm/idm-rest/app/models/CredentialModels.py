from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field

class IssuerModel(BaseModel):
    did: str = Field(..., alias='id', title="Issuer DID", description="Issuer Id. DID" )  # 
    additional_properties: dict = Field(..., alias='additionalProperties')  # 


class MembershipModel(BaseModel):
    membership_type: str = Field(..., alias='membershipType')  # "FullMember", // This will be Fixed. It could be "Participant"
    website: str #"www.whatever.com", //  Not required but...
    contact: str #"fizz.buzz@whatever.com", //  Contact is alredy being collected.
    since: str #"2023-01-01T00:00:00Z" //  Date when the credential was issued.


class CredentialSubjectModel(BaseModel):
    did: str = Field(..., alias='id', title="Credential DID", description="Credential DID." )  # "did:web:localhost%3A7083:ds2",
    claims: MembershipModel


class CredentialModel(BaseModel):
    credential_id: str = Field(..., alias='id', title="Credential Id", description="Credential Id." )  # Credential ID: "http://org.yourdataspace.com/credentials/2347",
    credential_type: List[str] = Field(..., alias='type')  #  List of Types["VerifiableCredential", "MembershipCredential"],
    issuer: IssuerModel
    issuance_date: int = Field(..., alias='issuanceDate')  # 
    expiration_date: Optional[int] = Field(None, alias='expirationDate')  # 
    credential_status: Optional[str] = Field(None, alias='credentialStatus')  # 
    description: Optional[str]
    name: Optional[str]
    credential_subject: List[CredentialSubjectModel]= Field(..., alias='credentialSubject')  # 

# {
#   "@context": [
#     "https://www.w3.org/2018/credentials/v1",
#     "https://w3id.org/security/suites/jws-2020/v1",
#     "https://www.w3.org/ns/did/v1",
#     {
#     "ds2-credentials": "https://w3id.org/ds2/credentials/",
#     "membership": "ds2-credentials:membership",
#     "membershipType": "ds2-credentials:membershipType",
#     "website": "ds2-credentials:website",
#     "contact": "ds2-credentials:contact",
#     "since": "ds2-credentials:since"
#     }
#   ],
#   "id": "http://org.yourdataspace.com/credentials/12345",
#   "type": [
#     "VerifiableCredential",
#     "http://org.yourdataspace.com#MembershipCredential"
#   ],
#   "issuer": "did:web:localhost%3A8370", //This value is fixed. This is our issuer server.
#   "issuanceDate": "2023-08-18T00:00:00Z", //The date when the credential was issued. Format: yyyy-MM-ddTHH:mm:ssZ
#   "credentialSubject": {
#     "id": "did:web:localhost%3A7083:ds2", // Here is where we will store the credential.
#     "membership": {
#     "membershipType": "FullMember", // This will be Fixed. It could be "Participant"
#     "website": "www.whatever.com", //  Not required but...
#     "contact": "fizz.buzz@whatever.com", //  Contact is alredy being collected.
#     "since": "2023-01-01T00:00:00Z" //  Date when the credential was issued.
#     }
#   }
# },