from pydantic import BaseModel, Field

class DocumentRequestModel(BaseModel):
    dataspace_id: str = Field(..., alias='dataspaceId')
    object_name: str = Field(..., alias='objectName')

