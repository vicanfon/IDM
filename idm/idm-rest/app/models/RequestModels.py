from datetime import datetime
from pydantic import BaseModel, Field

from ..utils.Constants import MembershipRequestStatus

class MembershipRequestUIModel(BaseModel):
    organization_id: str = Field(..., alias='organizationId')
    requested_by: str = Field(..., alias='requestedBy')
    dataspace_id: str = Field(..., alias='dataspaceId')

class MembershipResponseUIModel(BaseModel):
    request_id: str = Field(None, alias='id')
    status: MembershipRequestStatus = Field(..., alias='status')
    response_by: str = Field(None, alias='responseBy')

class MembershipRequestModel(BaseModel):
    requestId: str = Field(None, alias='id')
    organization_id: str = Field(..., alias='organizationId')
    requested_by: str = Field(..., alias='requestedBy')
    requested_date: datetime = Field(None, alias='requestedDate')
    dataspace_id: str = Field(..., alias='dataspaceId')
    status: MembershipRequestStatus = Field(..., alias='status')
    response_by: str = Field(None, alias='responseBy')
    response_date: datetime = Field(None, alias='responseDate')
    reject_reason: str = Field(None, alias='rejectReason')
    created_by: str = Field(None, alias='createdBy')
    created_at: datetime = Field(None, alias='createdAt')
    updated_by: str = Field(None, alias='updatedBy')
    updated_at: datetime = Field(None, alias='updatedAt')


# class CollaborationInsertModel(BaseModel):
#     success: bool
#     message: str
#     inserted_id: str = Field(..., alias='insertedId')
#     acknowledged: str
#     updated_at: Optional[str] = Field(..., alias='updatedAt')
#     error: Optional[str]

