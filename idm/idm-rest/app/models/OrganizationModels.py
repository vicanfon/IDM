# from datetime import datetime
# from typing import Optional, List
from typing import List
from pydantic import BaseModel, Field


class AgreementCredentialModel(BaseModel):
    verifiable_credential_id: str = Field(..., alias='verifiableCredentialId', title="Identifier", description="Identifier." )
    dataspace_id: str = Field(..., alias='dataspaceId', title="Dataspace Id", description="Dataspace Id." )


class ResponsibleModel(BaseModel):
    name: str = Field(..., alias='name', title="Name", description="Responsible Name." )
    email: str = Field(..., alias='email', title="Email", description="Responsible Email." )


class OrganizationModel(BaseModel):
    organization_id: str = Field(..., alias='id', title="Organization Id", description="Organization Id." )
    dataspace_Id: str = Field(..., alias='dataspaceId', title="Dataspace Id", description="Dataspace Id." )
    name: str = Field(..., alias='name', title="Name", description="Name." )
    did: str = Field(..., alias='did', title="DID", description="DID." )
    responsible: ResponsibleModel = Field(..., alias='responsible', title="Responsible", description="Responsible." )
    validated: bool = Field(..., alias='validated', title="Validated", description="Is Organization validated?" )
    credentials: List[AgreementCredentialModel]= Field(..., alias='credentials')

    #updatedBy: 
    #createdAt: 
    #createdBy: 
    #updatedAt: 
