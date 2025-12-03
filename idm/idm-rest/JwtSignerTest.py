# import os
# import jwt
import math
# import uuid
import traceback
from datetime import datetime

from app.components.JwtSigner import JwtSigner
from app.models.CredentialModels import CredentialModel, CredentialSubjectModel, MembershipModel, IssuerModel
from app.models.VerifiableCredentialModels import MembershipCredentialModel, VerifiableCredentialModel

def test():

    signer = JwtSigner()

    try:
        membership = MembershipModel(membershipType="FullMember",  # Cant it be change to DS2-PARTICIPANT?
                                     website="www.whatever.com",  # Not Required
                                     contact="fizz.buzz@whatever.com",
                                     since=datetime.now().isoformat())

        csm = CredentialSubjectModel(id="did:web:localhost%3A7083:ds2",
                                     membership=membership)

        credential_list = list()
        credential_list.append(csm)

        issuance_date = math.floor(datetime.now().timestamp())
        expiration_date = issuance_date + (60*60*24*5)
        credential = CredentialModel(id="http://org.yourdataspace.com/credentials/12345",
                                     type=["VerifiableCredential", "MembershipCredential"],
                                     issuer=IssuerModel(id="did:web:localhost%3A8370",additionalProperties={}),
                                     issuanceDate=issuance_date,
                                     expirationDate=expiration_date,
                                     credentialStatus=None,
                                     description="Description",
                                     name="name",
                                     credentialSubject=credential_list)

        credential_dict = credential.model_dump(by_alias=True)

        credential_dict["@context"] =  [
            "https://www.w3.org/2018/credentials/v1",
            "https://w3id.org/security/suites/jws-2020/v1",
            "https://www.w3.org/ns/did/v1",
            {
                "ds2-credentials": "https://w3id.org/ds2/credentials/",
                "membership": "ds2-credentials:membership",
                "membershipType": "ds2-credentials:membershipType",
                "website": "ds2-credentials:website",
                "contact": "ds2-credentials:contact",
                "since": "ds2-credentials:since"
            }
        ]

        vc = VerifiableCredentialModel(
            rawVc="",
            format="JWT",
            credential=credential
        )

        timestamp = math.floor(datetime.now().timestamp())
        participant_did="did:web:localhost%3A7083:ds2"
        ds2_credential = MembershipCredentialModel(
            id="40e24588-b510-41ca-966c-c1e0f57d1b14", # Create a new generated id
            participantId=participant_did,  #We will use our own Identity Hub plus the Participant Name
            timestamp=timestamp,
            issuerId="did:web:localhost%3A8370",
            holderId=participant_did,
            state=500,
            issuancePolicy=None,
            reissuancePolicy=None,
            verifiableCredential=vc)

        result = signer.generate_jwt(credential_dict,
                            ds2_credential,
                            participant_did)

        print(result)
        print(result.model_dump(by_alias=True))

        #signer.generate_jwt_path(os.path.join(os.getcwd(), 'assets\\credentials\\membership_vc.json'),
        #                    os.path.join(os.getcwd(),'assets\\credentials\\membership-credential.json'),
        #                    "did:web:localhost%3A7083:ds2")

        
    except Exception as ex:
        traceback.print_exc() 
        print(str(ex))

    print("Finish testing")

if __name__ == "__main__":
    test()

#{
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

# private_key = "-----BEGIN PRIVATE KEY-----\nMC4CAQAwBQYDK2VwBCIEIPtUxyxlhjOWetjIYmc98dmB2GxpeaMPP64qBhZmG13r\n-----END PRIVATE KEY-----\n"
# public_key = "-----BEGIN PUBLIC KEY-----\nMCowBQYDK2VwAyEA7p4c1IU6aA65FWn6YZ+Bya5dRbfd4P6d4a6H0u9+gCg=\n-----END PUBLIC KEY-----\n"
# encoded = jwt.encode({"some": "payload"}, private_key, algorithm="EdDSA")
# print(encoded)
# jwt.decode(encoded, public_key, algorithms=["EdDSA"])
# {'some': 'payload'}

