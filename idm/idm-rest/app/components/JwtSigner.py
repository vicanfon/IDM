import os
import re
import json
import math
import base64

import jwt
# from jose import jwt
# from pathlib import Path
from datetime import datetime

from ..models.VerifiableCredentialModels import MembershipCredentialModel
# from ..models.CredentialModels import CredentialModel

#ISSUER_PRIVATE_KEY_FILE_PATH = os.path.join(os.getcwd(), 'app\\assets\\issuer_private.pem')
ISSUER_PRIVATE_KEY_FILE_PATH = os.path.join(os.getcwd(), os.environ.get("PRIVATE_KEY", "app/assets/issuer_private.pem"))
ISSUER_PUBLIC_KEY_FILE_PATH = os.path.join(os.getcwd(), 'app\\assets\\issuer_public.pem')
ISSUER_DID_DOCUMENT_LOCAL = os.path.join(os.getcwd(), 'app\\assets\\issuer\\did.docker.json')
ISSUER_DID_DOCUMENT_K8S = os.path.join(os.getcwd(), 'app\\assets\\issuer\\did.k8s.json')
ISSUER_DID_DOCUMENT = os.path.join(os.getcwd(), 'app\\assets\\issuer\\did.json')
# DATASPACE_ISSUER_DID_LOCAL = "did:web:localhost%3A9876"
# DATASPACE_ISSUER_DID_K8S = "did:web:dataspace-issuer"
DATASPACE_ISSUER_DID_K8S = "did:web:localhost%3A8370"


class JwtSigner:

    def __init__(self):
        self.mapper = json

    def generate_issuer_did(self):
        print("generate_issuer_did")
        
        # // update issuer DID document with new public key

        issuer_did_document = ISSUER_DID_DOCUMENT

        # var publicKey = (PublicKey) new PemParser(mock()).parse(readFile(ISSUER_PUBLIC_KEY_FILE_PATH)).orElseThrow(f -> new RuntimeException(f.getFailureDetail()));
        public_key = self.read_file(ISSUER_PUBLIC_KEY_FILE_PATH)

        # var issuerJwk = CryptoConverter.createJwk(new KeyPair(publicKey, null));
        issuer_jwk = self.create_jwk(public_key)
        # var didDoc = mapper.readValue(issuerDidDocument, DidDocument.class);
        with open(issuer_did_document, 'r') as file:
            did_doc = json.load(file)

        # var issuerPk = didDoc.getVerificationMethod().get(0).getPublicKeyJwk();
        issuer_pk = did_doc['verificationMethod'][0]['publicKeyJwk']
        # issuerPk.clear();
        issuer_pk.clear()
        # issuerPk.putAll(issuerJwk.toPublicJWK().toJSONObject());
        issuer_pk.update(issuer_jwk)
        # Files.write(issuerDidDocument.toPath(), mapper.writeValueAsBytes(didDoc));
        with open(issuer_did_document, 'w') as file:
            json.dump(did_doc, file)


    def generate_jwt(self, credential: dict, verifiable_credential: MembershipCredentialModel, did: str):
        
        issuer_did = DATASPACE_ISSUER_DID_K8S
        
        # var header = new JWSHeader.Builder(JWSAlgorithm.EdDSA)
        #   .keyID(issuerDid + "#key-1")
        #   .type(JOSEObjectType.JWT)
        #   .build();
        header = {
            "kid": f"{issuer_did}#key-1",
            "typ": "JWT",
            "alg": "EdDSA"
        }

        # var credential = mapper.readValue(new File(rawCredentialFilePath), Map.class);
        #with open(raw_credential_file_path, 'r') as file:
        #    credential = json.load(file)

        # var claims = new JWTClaimsSet.Builder()
        #   .audience(did)
        #   .subject(did)
        #   .issuer(issuerDid)
        #   .claim("vc", credential)
        #   .issueTime(Date.from(Instant.now()))
        #   .build();
        claims = {
            "iss": issuer_did,
            "aud": did,
            "sub": did,
            "vc": credential,
            #"iat": math.floor(1741616043.777081)
            "iat": math.floor(datetime.now().timestamp()) # 1741616043.777081
        }
        # print(claims)
        
        # // this must be the path to the Credential issuer's private key

        # var privateKey = (PrivateKey) new PemParser(mock()).parse(readFile(ISSUER_PRIVATE_KEY_FILE_PATH)).orElseThrow(f -> new RuntimeException(f.getFailureDetail()));
        private_key = self.read_file(ISSUER_PRIVATE_KEY_FILE_PATH)
        
        # // sign raw credentials with new issuer public key

        # var jwt = new SignedJWT(header, claims);
        # jwt.sign(CryptoConverter.createSignerFor(privateKey));
        jwt_token = jwt.encode(claims, private_key, algorithm='EdDSA', headers=header)
        # jwt_token = jwt.encode(claims, private_key, algorithm="EdDSA")

        # // replace the "rawVc" field in the VC resources file, so that it gets seeded to the database

        # var content = Files.readString(vcResource.toPath());
        # content = self.read_file(vc_resource)
        #print(content)
        # var updatedContent = content.replaceFirst("\"rawVc\":.*,", "\"rawVc\": \"%s\",".formatted(jwt.serialize()));
        # updated_content = content.replace('"rawVc":.*,', f'"rawVc": "{jwt_token}",')
        # updated_content = re.sub('"rawVc":.*,', f'"rawVc": "{jwt_token}",', content)
        verifiable_credential.verifiable_credential.raw_vc = jwt_token
        #print(updated_content)
        # Files.write(vcResource.toPath(), updatedContent.getBytes());
        #with open(vc_resource, 'w') as file:
        #    file.write(updated_content)

        return verifiable_credential


    def generate_jwt_dict(self, credential: dict, verifiable_credential: dict, did: str):
        
        issuer_did = DATASPACE_ISSUER_DID_K8S
        
        # var header = new JWSHeader.Builder(JWSAlgorithm.EdDSA)
        #   .keyID(issuerDid + "#key-1")
        #   .type(JOSEObjectType.JWT)
        #   .build();
        header = {
            "kid": f"{issuer_did}#key-1",
            "typ": "JWT",
            "alg": "EdDSA"
        }

        # var credential = mapper.readValue(new File(rawCredentialFilePath), Map.class);
        #with open(raw_credential_file_path, 'r') as file:
        #    credential = json.load(file)

        # var claims = new JWTClaimsSet.Builder()
        #   .audience(did)
        #   .subject(did)
        #   .issuer(issuerDid)
        #   .claim("vc", credential)
        #   .issueTime(Date.from(Instant.now()))
        #   .build();
        claims = {
            "iss": issuer_did,
            "aud": did,
            "sub": did,
            "vc": credential,
            #"iat": math.floor(1741616043.777081)
            "iat": math.floor(datetime.now().timestamp()) # 1741616043.777081
        }
        # print(claims)
        
        # // this must be the path to the Credential issuer's private key

        # var privateKey = (PrivateKey) new PemParser(mock()).parse(readFile(ISSUER_PRIVATE_KEY_FILE_PATH)).orElseThrow(f -> new RuntimeException(f.getFailureDetail()));
        private_key = self.read_file(ISSUER_PRIVATE_KEY_FILE_PATH)
        
        # // sign raw credentials with new issuer public key

        # var jwt = new SignedJWT(header, claims);
        # jwt.sign(CryptoConverter.createSignerFor(privateKey));
        jwt_token = jwt.encode(claims, private_key, algorithm='EdDSA', headers=header)
        # jwt_token = jwt.encode(claims, private_key, algorithm="EdDSA")

        # // replace the "rawVc" field in the VC resources file, so that it gets seeded to the database

        # var content = Files.readString(vcResource.toPath());
        # content = self.read_file(vc_resource)
        #print(content)
        # var updatedContent = content.replaceFirst("\"rawVc\":.*,", "\"rawVc\": \"%s\",".formatted(jwt.serialize()));
        # updated_content = content.replace('"rawVc":.*,', f'"rawVc": "{jwt_token}",')
        # updated_content = re.sub('"rawVc":.*,', f'"rawVc": "{jwt_token}",', content)
        verifiable_credential["verifiableCredentialContainer"]["rawVc"] = jwt_token
        #print(updated_content)
        # Files.write(vcResource.toPath(), updatedContent.getBytes());
        #with open(vc_resource, 'w') as file:
        #    file.write(updated_content)

        return verifiable_credential


    def generate_jwt_path(self, raw_credential_file_path, vc_resource, did):
        
        issuer_did = DATASPACE_ISSUER_DID_K8S
        
        # var header = new JWSHeader.Builder(JWSAlgorithm.EdDSA)
        #   .keyID(issuerDid + "#key-1")
        #   .type(JOSEObjectType.JWT)
        #   .build();
        header = {
            "kid": f"{issuer_did}#key-1",
            "typ": "JWT",
            "alg": "EdDSA"
        }

        # var credential = mapper.readValue(new File(rawCredentialFilePath), Map.class);
        with open(raw_credential_file_path, 'r') as file:
            credential = json.load(file)

        # var claims = new JWTClaimsSet.Builder()
        #   .audience(did)
        #   .subject(did)
        #   .issuer(issuerDid)
        #   .claim("vc", credential)
        #   .issueTime(Date.from(Instant.now()))
        #   .build();
        claims = {
            "iss": issuer_did,
            "aud": did,
            "sub": did,
            "vc": credential,
            "iat": math.floor(1741616043.777081)
            # "iat": math.floor(datetime.now().timestamp()) # 1741616043.777081
        }
        print(claims)
        print(datetime.fromtimestamp(1741616043.777081))
        # // this must be the path to the Credential issuer's private key

        # var privateKey = (PrivateKey) new PemParser(mock()).parse(readFile(ISSUER_PRIVATE_KEY_FILE_PATH)).orElseThrow(f -> new RuntimeException(f.getFailureDetail()));
        private_key = self.read_file(ISSUER_PRIVATE_KEY_FILE_PATH)
        
        # // sign raw credentials with new issuer public key

        # var jwt = new SignedJWT(header, claims);
        # jwt.sign(CryptoConverter.createSignerFor(privateKey));
        jwt_token = jwt.encode(claims, private_key, algorithm='EdDSA', headers=header)
        # jwt_token = jwt.encode(claims, private_key, algorithm="EdDSA")

        # // replace the "rawVc" field in the VC resources file, so that it gets seeded to the database

        # var content = Files.readString(vcResource.toPath());
        content = self.read_file(vc_resource)
        print(content)
        # var updatedContent = content.replaceFirst("\"rawVc\":.*,", "\"rawVc\": \"%s\",".formatted(jwt.serialize()));
        # updated_content = content.replace('"rawVc":.*,', f'"rawVc": "{jwt_token}",')
        updated_content = re.sub('"rawVc":.*,', f'"rawVc": "{jwt_token}",', content)
        print(updated_content)
        # Files.write(vcResource.toPath(), updatedContent.getBytes());
        with open(vc_resource, 'w') as file:
            file.write(updated_content)


    @staticmethod
    def read_file(path):
        with open(path, 'r') as file:
            return file.read()


    @staticmethod
    def create_jwk(key):
        public_key_der = base64.urlsafe_b64encode(key.encode('utf-8')).decode('utf-8').strip('=')
        return {
            "kty": "RSA",
            "n": public_key_der,
            "alg": "RS256",
            "use": "sig"
        }


class InputOutputProvider:

    @staticmethod
    def provide_arguments():
        return [
            (
                os.path.join(os.getcwd(), '/data/assets/credentials/k8s/provider/membership_vc.json'),
                os.path.join(os.getcwd(), '/data/assets/credentials/k8s/provider/membership-credential.json'),
                "did:web:localhost%3A7083:ds2"
                #, DATASPACE_ISSUER_DID_K8S
                #, ISSUER_DID_DOCUMENT_K8S
            ),
            (
                os.path.join(os.getcwd(), '/data/assets/credentials/k8s/provider/dataprocessor_vc.json'),
                os.path.join(os.getcwd(), '/data/assets/credentials/k8s/provider/dataprocessor-credential.json'),
                "did:web:localhost%3A7083:ds2"
                #, DATASPACE_ISSUER_DID_K8S
                #, ISSUER_DID_DOCUMENT_K8S
            ),
            # (
            #     os.path.join(os.getcwd(), '../../deployment/assets/credentials/local/provider/unsigned/membership_vc.json'),
            #     os.path.join(os.getcwd(), '../../deployment/assets/credentials/local/provider/membership-credential.json'),
            #     "did:web:provider-identityhub%3A7083:bob",
            #     DATASPACE_ISSUER_DID_LOCAL,
            #     ISSUER_DID_DOCUMENT_LOCAL
            # ),
            # (
            #     os.path.join(os.getcwd(), '../../deployment/assets/credentials/local/provider/unsigned/dataprocessor_vc.json'),
            #     os.path.join(os.getcwd(), '../../deployment/assets/credentials/local/provider/dataprocessor-credential.json'),
            #     "did:web:provider-identityhub%3A7083:bob",
            #     DATASPACE_ISSUER_DID_LOCAL,
            #     ISSUER_DID_DOCUMENT_LOCAL
            # ),
            # (
            #     os.path.join(os.getcwd(), '/data/assets/credentials/k8s/consumer/membershipDs2_vc.json'),
            #     os.path.join(os.getcwd(), '/data/assets/credentials/k8s/consumer/membershipDs2-credential.json'),
            #     "did:web:consumer-identityhub%3A7083:alice",
            #     DATASPACE_ISSUER_DID_K8S,
            #     ISSUER_DID_DOCUMENT_K8S
            # ),
            # (
            #     os.path.join(os.getcwd(), '/data/assets/credentials/k8s/consumer/dataprocessor_vc.json'),
            #     os.path.join(os.getcwd(), '/data/assets/credentials/k8s/consumer/dataprocessor-credential.json'),
            #     "did:web:consumer-identityhub%3A7083:alice",
            #     DATASPACE_ISSUER_DID_K8S,
            #     ISSUER_DID_DOCUMENT_K8S
            # )
            # (
            #     os.path.join(os.getcwd(), '../../deployment/assets/credentials/local/consumer/unsigned/membership_vc.json'),
            #     os.path.join(os.getcwd(), '../../deployment/assets/credentials/local/consumer/membership-credential.json'),
            #     "did:web:consumer-identityhub%3A7083:alice",
            #     DATASPACE_ISSUER_DID_LOCAL,
            #     ISSUER_DID_DOCUMENT_LOCAL
            # ),
            # (
            #     os.path.join(os.getcwd(), '../../deployment/assets/credentials/local/consumer/unsigned/dataprocessor_vc.json'),
            #     os.path.join(os.getcwd(), '../../deployment/assets/credentials/local/consumer/dataprocessor-credential.json'),
            #     "did:web:consumer-identityhub%3A7083:alice",
            #     DATASPACE_ISSUER_DID_LOCAL,
            #     ISSUER_DID_DOCUMENT_LOCAL
            # )
        ]


# package org.eclipse.edc.demo.dcp;

# import com.fasterxml.jackson.databind.ObjectMapper;
# import com.nimbusds.jose.JOSEException;
# import com.nimbusds.jose.JOSEObjectType;
# import com.nimbusds.jose.JWSAlgorithm;
# import com.nimbusds.jose.JWSHeader;
# import com.nimbusds.jwt.JWTClaimsSet;
# import com.nimbusds.jwt.SignedJWT;
# import org.eclipse.edc.iam.did.spi.document.DidDocument;
# import org.eclipse.edc.keys.keyparsers.PemParser;
# import org.eclipse.edc.security.token.jwt.CryptoConverter;
# import org.junit.jupiter.api.extension.ExtensionContext;
# import org.junit.jupiter.params.ParameterizedTest;
# import org.junit.jupiter.params.provider.Arguments;
# import org.junit.jupiter.params.provider.ArgumentsProvider;
# import org.junit.jupiter.params.provider.ArgumentsSource;

# import static org.mockito.Mockito.mock;

# /**
#  * Use this test to read a verifiable credential from the file system, and sign it with a given private key. You will need:
#  * <ul>
#  *     <li>A JSON file containing the VC</li>
#  *     <li>A public/private key pair in either JWK or PEM format</li>
#  * </ul>
#  */
# @SuppressWarnings("NewClassNamingConvention")
# public class JwtSigner {

#     private final ObjectMapper mapper = new ObjectMapper();

#     @ParameterizedTest
#     @ArgumentsSource(InputOutputProvider.class)
#     void generateJwt(String rawCredentialFilePath, File vcResource, String did, String issuerDid, File issuerDidDocument) throws JOSEException, IOException {

#     }

#     private String readFile(String path) {
#         try {
#             return Files.readString(Paths.get(path));
#         } catch (IOException e) {
#             throw new RuntimeException(e);
#         }
#     }

#     private static class InputOutputProvider implements ArgumentsProvider {
#         @Override
#         public Stream<? extends Arguments> provideArguments(ExtensionContext extensionContext) {
#             return Stream.of(

#                     // PROVIDER credentials, K8S and local
#                     //Arguments.of(System.getProperty("user.dir") + "/../../deployment/assets/credentials/k8s/provider/membershipB_vc.json",
#                     //        new File(System.getProperty("user.dir") + "/../../deployment/assets/credentials/k8s/provider/membershipB-credential.json"),
#                     //        "did:web:provider-identityhub%3A7083:bob", DATASPACE_ISSUER_DID_K8S, ISSUER_DID_DOCUMENT_K8S),

#                     Arguments.of(System.getProperty("user.dir") + "/../../deployment/assets/credentials/k8s/provider/membershipDs2_vc.json",
#                             new File(System.getProperty("user.dir") + "/../../deployment/assets/credentials/k8s/provider/membershipDs2-credential.json"),
#                             "did:web:provider-identityhub%3A7083:bob", DATASPACE_ISSUER_DID_K8S, ISSUER_DID_DOCUMENT_K8S),

#                     Arguments.of(System.getProperty("user.dir") + "/../../deployment/assets/credentials/k8s/provider/dataprocessor_vc.json",
#                             new File(System.getProperty("user.dir") + "/../../deployment/assets/credentials/k8s/provider/dataprocessor-credential.json"),
#                             "did:web:provider-identityhub%3A7083:bob", DATASPACE_ISSUER_DID_K8S, ISSUER_DID_DOCUMENT_K8S),

#                     Arguments.of(System.getProperty("user.dir") + "/../../deployment/assets/credentials/local/provider/unsigned/membership_vc.json",
#                             new File(System.getProperty("user.dir") + "/../../deployment/assets/credentials/local/provider/membership-credential.json"),
#                             "did:web:provider-identityhub%3A7083:bob", DATASPACE_ISSUER_DID_LOCAL, ISSUER_DID_DOCUMENT_LOCAL),

#                     Arguments.of(System.getProperty("user.dir") + "/../../deployment/assets/credentials/local/provider/unsigned/dataprocessor_vc.json",
#                             new File(System.getProperty("user.dir") + "/../../deployment/assets/credentials/local/provider/dataprocessor-credential.json"),
#                             "did:web:provider-identityhub%3A7083:bob", DATASPACE_ISSUER_DID_LOCAL, ISSUER_DID_DOCUMENT_LOCAL),

#                     // CONSUMER credentials, K8S and local
#                     //Arguments.of(System.getProperty("user.dir") + "/../../deployment/assets/credentials/k8s/consumer/membershipA_vc.json",
#                     //        new File(System.getProperty("user.dir") + "/../../deployment/assets/credentials/k8s/consumer/membershipA-credential.json"),
#                     //        "did:web:consumer-identityhub%3A7083:alice", DATASPACE_ISSUER_DID_K8S, ISSUER_DID_DOCUMENT_K8S),

#                     Arguments.of(System.getProperty("user.dir") + "/../../deployment/assets/credentials/k8s/consumer/membershipDs2_vc.json",
#                             new File(System.getProperty("user.dir") + "/../../deployment/assets/credentials/k8s/consumer/membershipDs2-credential.json"),
#                             "did:web:consumer-identityhub%3A7083:alice", DATASPACE_ISSUER_DID_K8S, ISSUER_DID_DOCUMENT_K8S),
                            
#                     Arguments.of(System.getProperty("user.dir") + "/../../deployment/assets/credentials/k8s/consumer/dataprocessor_vc.json",
#                             new File(System.getProperty("user.dir") + "/../../deployment/assets/credentials/k8s/consumer/dataprocessor-credential.json"),
#                             "did:web:consumer-identityhub%3A7083:alice", DATASPACE_ISSUER_DID_K8S, ISSUER_DID_DOCUMENT_K8S),

#                     Arguments.of(System.getProperty("user.dir") + "/../../deployment/assets/credentials/local/consumer/unsigned/membership_vc.json",
#                             new File(System.getProperty("user.dir") + "/../../deployment/assets/credentials/local/consumer/membership-credential.json"),
#                             "did:web:consumer-identityhub%3A7083:alice", DATASPACE_ISSUER_DID_LOCAL, ISSUER_DID_DOCUMENT_LOCAL),

#                     Arguments.of(System.getProperty("user.dir") + "/../../deployment/assets/credentials/local/consumer/unsigned/dataprocessor_vc.json",
#                             new File(System.getProperty("user.dir") + "/../../deployment/assets/credentials/local/consumer/dataprocessor-credential.json"),
#                             "did:web:consumer-identityhub%3A7083:alice", DATASPACE_ISSUER_DID_LOCAL, ISSUER_DID_DOCUMENT_LOCAL)

#             );
#         }
#     }
# }
