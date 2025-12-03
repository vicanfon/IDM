import os
import traceback

from bson import ObjectId
from datetime import datetime, timedelta

from pymongo.database import Database
# from pymongo.collection import Collection

from ..components import MongoDataAccess

from ..routers import Organizations
from ..routers import Issuer
from ..routers import Collaboration

from ..components.IdentityHub import IdentityHub
from ..models.IssuerModels import SignModel, DataspaceCredentialModel

# from ..utils.Constants import UTF_8, ASCII
from ..utils.Constants import MongoCollections, CollaborationStatus


LOCAL_DID = os.getenv("LOCAL_DID", "did:web:192.168.50.231%3A7083")


class GenerateCredentials:
    db: Database

    def __init__(self):
        self.db = MongoDataAccess.get_db()
        
    
    def __del__(self):
        MongoDataAccess.close_db(self.db)


    async def generate_membership_credentials(self, organization_name, organization_did, organization_website, 
                                              responsible_name, responsible_email):
        """
        Generate the Membership credential and the participant in the Identity Hub.
        """
        credential_exists = False
        # TODO: Validate that the Membership credentials has not been created yet.
        # Get the list of credentials for the organization.
        credentials = await Issuer.credential_list(organization_did)
        
        if credentials is not None and isinstance(credentials, list):
            for cred in credentials:
                
                if "verifiableCredential" in cred and "credential" in cred["verifiableCredential"] \
                    and "type" in cred["verifiableCredential"]["credential"] and \
                    "MembershipCredential" in cred["verifiableCredential"]["credential"]["type"]:
                    
                    print(f"Membership credential already exists for organization {organization_name}.")
                    credential_exists = True
                    response = cred
                    break
        
        if not credential_exists:
            now = datetime.now()
            # Finally. Create the Membership credential and the participant in the Identity Hub.
            model = SignModel(organizationName=organization_name,
                          organizationDid=organization_did,
                          useDs2Did=True,
                          expirationDate=(now + timedelta(days=365)).isoformat(),
                          fullname=responsible_name,
                          email=responsible_email,
                          website=organization_website)
        
            response = await Issuer.create_membership_cred(model)

        # print("generate_membership_credentials: response", response)
        
        return response


    # def update_organization_dataspace(self, model: OrganizationModel):
    def update_organization_dataspace(self, organization_id: str, organization_did: str, dataspace_id: str, updated_by: str, requested_by: str):
        
        # What to update?
        #  - dataspaceId
        #  - Did (LocalDid + OrganizationName)
        #  - updatedBy
        #  - updatedAt

        coll = self.db[MongoCollections.ORGANIZATIONS.value]

        now = datetime.now()
        org = dict()
        
        org["updatedAt"] = now
        org["updatedBy"] = updated_by
        org["did"] = organization_did
        org["dataspaceId"] = dataspace_id

        result_upd = coll.update_one({ "_id": ObjectId(organization_id) }, { "$set": org })

        # print(f"Update Result: {result_upd.raw_result}")

        result = {
            "acknowledged": result_upd.acknowledged,
            "upsertedId": result_upd.upserted_id,
            "matchedCount": result_upd.matched_count,
            "modifiedCount": result_upd.modified_count,
            "did": org["did"],
            "updatedAt": now
            }

        print(f"update_organization_dataspace - Update Result: {result}")
        
        # Update User company Id
        # coll_user = self.db[MongoCollections.USERS.value]
        # coll_user.update_one({"username": requested_by }, { "$set": { "organizationId": str(organization_id) } })

        return result


    async def generate_credentials(self, organization_id: str, dataspace_id: str, 
                             updated_by: str, requested_by: str):
        
        result = list()
        org = await Organizations.get_entity(organization_id)
        # org["did"] = f"{LOCAL_DID}:{org["name"]}"  #"did:web:localhost%3A7083:ds2" #Name is comming from the calling Method.

        organization_website= ""
        if "properties" in org and "website" in org["properties"]:
            organization_website = org["properties"]["website"]

        # Then we will update the Organization with the new DataspaceId and the new DID.
        # org_update = self.update_organization_dataspace(organization_id, org["did"], dataspace_id, updated_by, requested_by)
        # print("org_update - ", org_update)
        
        # First We will create the Membership credential and the participant in the Identity Hub.
        membership = await self.generate_membership_credentials(org["name"], org["did"], organization_website,
                                                          org["responsible"]["name"], org["responsible"]["email"])
        # return dict(message="Success", did=did, id=ds2_credential.credential_id)
            
        # print("membership - ", membership)
        result.append({"verifiableCredentialId": membership["id"], "credentialType": "MembershipCredential",  
                       "organizationId": organization_id, "success": True, "error":"" })

        

        #if org_update["acknowledged"] == True:
        # Finally, we will create the Agreement credentials looping though the list of datapace collaboration list.

        # Loop through the list of dataspace collaboration list.
        collaboration_list = await Collaboration.get_collaboration_by_dataspace_id(dataspace_id)
        # print("collaboration_list - ", collaboration_list)
        for collaboration in collaboration_list:
            try: 
                if "status" in collaboration and collaboration["status"] == CollaborationStatus.ACTIVE.value:
                    # Get the expiration date from the collaboration.
                    expiration_date = collaboration["expirationDate"]
                    
                    # Create the agreement credentials.

                    model = DataspaceCredentialModel(organizationId=organization_id,
                                        organizationName=org["name"],
                                        dataspaceName=collaboration["dataspace"]["name"],
                                        organizationDid=org["did"],
                                        dataspaceId=collaboration["dataspace"]["id"],
                                        expirationDate=expiration_date.isoformat(), 
                                        fullname=org["responsible"]["name"], 
                                        email=org["responsible"]["email"], 
                                        website=organization_website)

                    response = await Issuer.create_agreement_cred(model)
                    print("generate_agreement_credentials - response: ", response)
        
                    # dict(message="Success", did=did, id=vc_id)
                
                    result.append({"verifiableCredentialId": response["id"], "credentialType": "AgreementCredential",
                                    "organizationId": organization_id, "dataspaceId": collaboration["dataspace"]["id"],
                                    "success": True, "error":"" })
                                    
            except Exception as ex:
                print(f"Error generating agreement credentials: {ex}.")
                traceback.print_exc() 
                result.append({"verifiableCredentialId": None, "credentialType": "AgreementCredential",
                                "organizationId": organization_id, "dataspaceId": collaboration["dataspace"]["id"],
                                "success": False, "error": str(ex) })

        return result

#   {
#     "establishedAt": "2025-03-27T13:52:43.706000",
#     "expirationDate": "2026-03-27T13:52:43.706000",
#     "status": "CANCELLED",
#     "dataspaceA": "67d35bc21076a8a366257b63",
#     "dataspaceB": "67db1066d6122301cfadc03e",
#     "collaborationRequestId": "67e4008c2dd95508d4da12b8",
#     "createdAt": "2025-03-27T13:52:43.706000",
#     "updatedAt": "2025-03-28T17:15:32.671000",
#     "cancelledBy": "dsc",
#     "updatedBy": "dsc",
#     "id": "67e5582b181eb15bcc479048",
#     "dataspace": {
#       "name": "Dataspace C",
#       "did": "did:web:www.dsc.com",
#       "responsible": {
#         "name": "Mary Jane",
#         "email": "mary.jane@dsc.com"
#       },
#       "properties": {
#         "description": "Dataspace C. Source of data",
#         "website": "www.dsc.com"
#       },
#       "updatedAt": "2025-03-19T18:43:50.735000",
#       "id": "67db1066d6122301cfadc03e"
#     }
#   },


    async def revoke_credentials(self, organization, dataspace_id: str):
                                 # updated_by: str, requested_by: str):
        
        result = list()
        coll_coll = self.db[MongoCollections.COLLABORATION.value]
        
        # Step 1: Get dataspaces linked to the organization.
        print("Dataspaces liked list: ", organization["dataspaces"])

        # Step 2: Get the list of dataspaces collaboration.
        ds_coll_list = set()
        revoking_list = set()
        
        for ds in organization["dataspaces"]:
            print("Dataspace - ", ds)
            collaboration_list = coll_coll.find({"$or": [{"dataspaceA": ObjectId(ds["dataspaceId"])}, {"dataspaceB": ObjectId(ds["dataspaceId"])}]})
            
            # Loop through the list of dataspace collaboration list.
            for collaboration in collaboration_list:
                print("collaboration - ", collaboration)
                if "status" in collaboration and collaboration["status"] == CollaborationStatus.ACTIVE.value:
                    print(f"Revoking dataspace: { dataspace_id } - Organization Dataspace: {ds["dataspaceId"]}")
                    if ds["dataspaceId"] == dataspace_id:
                        # Step 4: Get the collaborations that will be removed: Revoking list.
                        revoking_list.add(str(collaboration["dataspaceB"]) if collaboration["dataspaceA"] == ObjectId(ds["dataspaceId"]) else str(collaboration["dataspaceA"]))
                    else:
                        # Step 3: Get the dataspace Collaboration that is being revoked.
                        ds_coll_list.add(str(collaboration["dataspaceB"]) if collaboration["dataspaceA"] == ObjectId(ds["dataspaceId"]) else str(collaboration["dataspaceA"]))

        # Step 5: Remove the dataspaces collbaration from other dataspaces.
        print("ds_coll_list - ", list(ds_coll_list))  
        print("revoking_list - ", list(revoking_list))
        for item in ds_coll_list:
            if item in revoking_list:
                revoking_list.remove(item)

        print("revoking_list (merged) - ", list(revoking_list))
        to_remove = set()

        print("Organization Credentials - ", organization["credentials"])
        for c in organization["credentials"]:
            if "dataspaceId" in c and c["dataspaceId"] in revoking_list:
                to_remove.add(c["verifiableCredentialId"])

        print("Credentials to remove: - ", list(to_remove))
        
        identity = IdentityHub()
        # Step 6: Get the Organization Credential list.
        credential_list = identity.credential_list(organization["did"])

        # Step 7: Revoke the credentials in the Revoking list.
        for credential in credential_list:
            
            if credential["participantContextId"] == organization["did"]:
                print("credential ID - ", credential["id"])
                if "id" in credential and credential["id"] in to_remove:
                    print("Revoke credential - ", credential["id"])
                    
                    # Remove Credential from IdentityHub.
                    response = identity.credential_delete(organization["did"], credential["id"])
                    print("credential_revoke - response: ", response)

                    # Remove Credential from Organization.
                    result.append(credential["id"])
                else:
                    print(f"Credential NOT IN revoking_list - {credential["id"]}")
            else:
                print(f"Credential issued for other User - {credential["id"]} - {credential["participantContextId"]}")
        
        # Return the credentials that were removed.
        return result
