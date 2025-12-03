from pydantic import BaseModel, Field

from ..utils.Constants import CollaborationRequestStatus

class CollaborationRequestModel(BaseModel):
    requestedByUser: str
    requestedByDataspace: str
    requestedToDataspace: str


# class CollaborationInsertModel(BaseModel):
#     success: bool
#     message: str
#     inserted_id: str = Field(..., alias='insertedId')
#     acknowledged: str
#     updated_at: Optional[str] = Field(..., alias='updatedAt')
#     error: Optional[str]


class CollaborationDecisionModel(BaseModel):
    coll_request_id: str = Field(..., alias='collaborationRequestId')
    username: str
    decision: CollaborationRequestStatus


class CollaborationDecisionModel(BaseModel):
    coll_request_id: str = Field(..., alias='collaborationRequestId')
    username: str
    decision: CollaborationRequestStatus

class CollaborationRemoveModel(BaseModel):
    collaboration_id: str = Field(..., alias='collaborationId')
    username: str
