from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field


class SignModel(BaseModel):
    organization_name: str = Field(..., alias='organizationName')
    organization_did: str = Field(..., alias='organizationDid')
    use_ds2_did: bool = Field(..., alias='useDs2Did')
    expiration_date: str = Field(..., alias='expirationDate')
    fullname: str 
    email: str
    website: Optional[str]


class DataspaceCredentialModel(BaseModel):
    organization_id: str = Field(..., alias='organizationId')
    dataspace_name: str = Field(..., alias='dataspaceName')
    organization_did: str = Field(..., alias='organizationDid')
    dataspace_id: str = Field(..., alias='dataspaceId')
    expiration_date: str = Field(..., alias='expirationDate')
    organization_name: str = Field(..., alias='organizationName')
    fullname: str 
    email: str
    website: Optional[str]


class RemoveCredentialModel(BaseModel):
    organization_id: str = Field(..., alias='organizationId')
    participant_did: str = Field(..., alias='participantDid')
    credential_id: str = Field(..., alias='credentialId')
    dataspace_id: str = Field(..., alias='dataspaceId')
