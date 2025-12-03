const LocalValues = {
  USER: "DS2_USER",
  User: {
    USERNAME: "user_username",
    AUTHENTICATED: "user_authenticated",
    DATASPACE_ID: "user_dataspaceId",
    USER_ID: "user_id",
    ORGANIZATION_ID: "user_organizationId",
  }
};

const DataspaceValidationMethods = {
  AZURE_AD_B2C: { value: "azure-ad-b2c", text: "Azure Active Directory B2C" },
  DID: { value: "did", text: "DID" },
  DAPS: { value: "daps", text: "Dynamic Attribute Provisioning Service (DAPS)" },
  KEYCLOAK: { value: "keycloak", text: "Keycloak" },
  DATASPACE_AUTHORITY: { value: "dataspace-authority", text: "Validated by dataspace authority" },
};

const ToastValues = {
  INFO: "info",
  DANGER: "danger",
  WARNING: "warn"
};

const CollaborationRequestStatus = {
  REQUESTED: 'REQUESTED',
  APPROVED: 'APPROVED',
  REJECTED: 'REJECTED'
};

const MembershipRequestStatus = {
  REQUESTED: 'REQUESTED',
  ACCEPTED: 'ACCEPTED',
  REJECTED: 'REJECTED',
  REVOKED: 'REVOKED'
};

const MembershipRequestQuery = {
  ORGANIZATION: 'ORGANIZATION',
  DATASPACE: 'DATASPACE',
  USER: 'USER',
};

const TagTypes = {
  ORGANIZATION: 'ORGANIZATION',
  DATASPACE: 'DATASPACE',
};

const ApplicationEvents = {
  LOGIN: 'login',
  USER: 'user',
};

const StepProgressStatus = {
  ERROR: 'error',
  FINISHED: 'finished',
  PENDING: 'pending',
  WORKING: 'working',
};

const KeycloakValidationValues = {
  TOKEN:          'ds2-keycloak-token',
  REFRESH_TOKEN:  'ds2-keycloak-refresh',
  URL:            'ds2-keycloak-url',
  REALM:          'ds2-keycloak-realm',
  CLIENT_ID:      'ds2-keycloak-client-id'
};

const AzureValidationValues = {
  TOKEN: 'ds2-azure-token',
  //REFRESH_TOKEN: 'ds2-keycloak-refresh',
  CLIENT_ID: 'ds2-azure-client-id',
  API_ID: 'ds2-azure-api-id',
  FLOW_NAME: 'ds2-azure-flow-name'
};

var ResultStatus = {
  SUCCESS: 'success',
  FAILURE: 'failure',
  ERROR: 'error'
};

var FileExtensions = {
  WORD: ['.docx', '.doc', '.dotx', '.dot', '.docm', '.dotm'],
  EXCEL: ['.xlsx', '.xls', '.xlsm', '.xltx', '.xltm', '.csv', '.xlsb'],
  PDF: ['.pdf', '.fdf', '.xfdf', '.pdfxml', '.pdx', '.xdp'],
  ZIP: ['.zip', '.zipx', '.rar', '.7z', '.tar', '.tar.gz', '.gz', '.bz2'],
  TEXT: ['.txt', '.md', '.csv', '.log', '.json', '.xml', '.yaml', '.yml', '.ini', '.rtf', '.tsv'],
  POWERPOINT: ['.pptx', '.ppt', '.potx', '.pot', '.ppsx', '.pps', '.ppam', '.sldx', '.sldm'],
  IMAGE: ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.tif', '.webp', '.svg', '.ico'],
  AUDIO: ['.mp3', '.wav', '.aac', '.flac', '.ogg', '.wma', '.m4a', '.aiff', '.opus', '.mid', '.midi'],
  VIDEO: ['.mp4', '.webm', '.mkv', '.mov', '.avi', '.flv', '.wmv', '.ts', '.3gp']
};

const VALID_RESPONSE_CODES = [200, 201, 204];
//const VALID_RESPONSE_CODES = [200, 201, 204, 404]; //Testing...

const HTML_NOT_FOUND_CODE = 404;

const Constants = {
  LocalValues,
  ToastValues,
  CollaborationRequestStatus,
  MembershipRequestStatus,
  MembershipRequestQuery,
  TagTypes,
  ApplicationEvents,
  DataspaceValidationMethods,
  StepProgressStatus,
  KeycloakValidationValues,
  AzureValidationValues,
  ResultStatus,
  FileExtensions,
  HTML_NOT_FOUND_CODE,
  VALID_RESPONSE_CODES
};

export default Constants;

