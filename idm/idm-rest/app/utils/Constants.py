from enum import Enum

UTF_8 = 'utf-8'
ASCII = 'ascii'
VALID_RESPONSE_CODES = [200, 201, 204 ]
# VALID_RESPONSE_CODES = [200, 201, 204, 404]  # Testing propouses

class MongoCollections(str, Enum):
    DATASPACES              = 'Dataspaces'
    COLLABORATION           = 'Collaboration'
    COLLABORATION_REQUEST   = 'CollaborationRequest'
    CONFIGURATIONS          = 'ds2_configuration'
    CREDENTIALS             = 'Credentials'
    ORGANIZATIONS           = 'Organizations'   
    USERS                   = 'Users'
    MEMBERSHIP_REQUEST      = 'MembershipRequest'
    CATALOGS                = 'Catalogs'
    TAGS                    = 'Tags'


class CollaborationStatus(str, Enum):
    ACTIVE      = 'ACTIVE'
    EXPIRED     = 'EXPIRED'
    CANCELLED   = 'CANCELLED'
    

class CollaborationRequestStatus(str, Enum):
    REQUESTED      = 'REQUESTED'
    APPROVED       = 'APPROVED'
    REJECTED       = 'REJECTED'

class MembershipRequestStatus(str, Enum):
    REQUESTED      = 'REQUESTED'
    ACCEPTED       = 'ACCEPTED'
    REJECTED       = 'REJECTED'
    REVOKED        = 'REVOKED'
    
class MembershipRequestQuery(str, Enum):
    ORGANIZATION   = 'ORGANIZATION'
    DATASPACE      = 'DATASPACE'
    USER           = 'USER'

class DataspaceValidationMethods(str, Enum):
  AZURE_AD_B2C          = "azure-ad-b2c"
  DAPS                  = "daps"
  DATASPACE_AUTHORITY   = "dataspace-authority"
  DID                   = "did"
  KEYCLOAK              = "keycloak"
  