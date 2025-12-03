import re
import base64
import requests
import logging
import traceback

from http import HTTPStatus
from urllib.parse import unquote
 
from authlib.jose import JsonWebKey, jwt
from authlib.jose.errors import JoseError

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

from cryptography.hazmat.primitives.asymmetric import ed25519, rsa, ec
from cryptography.hazmat.primitives import serialization, hashes

# Updated regex pattern to match "did:web:domain:optional-subject"
DID_WEB_PATTERN = r"^did:web:[a-zA-Z0-9%.-]+(:[a-zA-Z0-9._-]+)*$"

def validate_did_web(did):
    return bool(re.match(DID_WEB_PATTERN , did))


def get_did_document(did_web):
    """Fetch the DID document from the given DID:web identifier."""
    
    did_web = did_web.replace("did:web:", "").replace(":", "/")
    print(f"did_web: {did_web}")
    #url = f"https://{did_web}/.well-known/did.json"
    url = f"http://{did_web}/.well-known/did.json"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        return {"valid": True, 
                "message": "",
                "response": response.json()}

    except requests.RequestException as e:
        print(f"Error fetching DID document: {e} from {url}.")
        
        return {"valid": False, 
                "message": f"Error fetching DID document: {e} from {url}.",
                "response": None}


def validate_keys(did_document):
    """Validate cryptographic keys and verify their formats."""
    if "verificationMethod" not in did_document:
        print("No verification methods found.")
        return {"valid": False, 
                "message": f"No verification methods found. 'verificationMethod'",
                "response": None}
    
    for method in did_document["verificationMethod"]:
        key_id = method.get("id", "Unknown ID")
        key_type = method.get("type", "Unknown Type")

        if "publicKeyJwk" in method:
            public_key = method["publicKeyJwk"]
            print(f"Key ID: {key_id}, Type: {key_type}, JWK Format Valid: {is_valid_jwk(public_key)}")
        elif "publicKeyBase58" in method:
            public_key = method["publicKeyBase58"]
            print(f"Key ID: {key_id}, Type: {key_type}, Base58 Format Valid: {is_valid_base58(public_key)}")
        else:
            print(f"Key ID: {key_id}, Type: {key_type}, No valid key found.")
            return {"valid": False, 
                "message": f"Key ID: {key_id}, Type: {key_type}, No valid key found.",
                "response": None}


def is_valid_jwk(jwk):
    """Basic check for a valid JWK format."""
    return all(k in jwk for k in ["kty", "crv", "x"])


def is_valid_base58(key):
    """Check if the key is a valid Base58 encoded string."""
    try:
        base64.b64decode(key)  # Base58 validation can be extended
        return True
    except Exception:
        return False


def verify_signature(public_key, signature, message):
    """Verify a digital signature using Ed25519 or ECDSA."""
    try:
        if isinstance(public_key, ed25519.Ed25519PublicKey):
            public_key.verify(signature, message)
            print("Ed25519 signature valid.")
            return True
        elif isinstance(public_key, ec.EllipticCurvePublicKey):
            public_key.verify(signature, message, ec.ECDSA(hashes.SHA256()))
            print("ECDSA signature valid.")
            return True
    except Exception as e:
        print(f"Signature verification failed: {e}")
        return False


def validate_did(did: str):
    # Example usage
    #did = "did:web:example.com"
    # We will validate did structure
    # Example usage
    #test_did = "did:web:example.com:user"
    print(f"validate_did: {did}")  # Output: True

    # First we need to validate that the DID has a valid structure
    if (not validate_did_web(did)):
        return {"valid": False, 
                "message": "DID is not a valid structure. It was expected something like 'did:web:www.example.com:user'",
                "response": None}

    print("get_did_document(did)")
    # Now, we need to get the did document.
    result = get_did_document(did)
    
    if result["valid"]:
        print("validate_keys(result['response'])")
        result = validate_keys(result["response"])
        # Here we need to get the credentials from issuer.
        # if result["valid"]:
        #    result = verify_signature("", "", "")

    return result



def ValidateCredential(public_jwk: dict, jwt_token: str):
    try: 
        # Load the public key
        jwk = JsonWebKey.import_key(public_jwk)

        # Decode and verify the JWT
        claims = jwt.decode(jwt_token, key=jwk)
        claims.validate()  # Optional: validates exp, nbf, etc.

        print(claims)
        return {"valid": True, "message": "JWT is valid." }
                
    except JoseError as e:
        print("JWT validation failed:", str(e))
        traceback.print_exc()
        return {"valid": False, "message": "JWT is valid." }

def IsValidWebDid(did: str):
    """
    Validate did:web syntax and return the corresponding URL to the DID document
    (i.e., "http://<domain>[/<path>]/.well-known/did.json") on success,
    or return False on failure. Error conditions are printed and logged.

    Behavior mirrors the original JS:
    - expects format: did:web:<domain>[:<path segments separated by :>]
    - performs domain validation with a regex and path validation with an RFC-URL-safe regex
    """
    result = {
        "valid": False,
        "message": "",
        "url": ""
        }

    if not isinstance(did, str):
        result["message"] = "Invalid input: did must be a string."
        print(result["message"])
        return result
    
    did_array = did.split(":")
    if len(did_array) < 3:
        result["message"] = "Invalid DID format. Please enter a valid did:web DID."
        print(result["message"])
        return result

    if did_array[0] != "did":
        result["message"] = f"Invalid DID format. DID must start with 'did'. It starts with: {did_array[0]}"
        print(result["message"])
        return result

    if did_array[1] != "web":
        result["message"] = f"Invalid DID format. DID method must be 'web'. Web method is: {did_array[1]}"
        print(result["message"])
        return result

    # Domain validation regex (kept equivalent to the JS version)
    did_web_regex = re.compile(r'^[a-zA-Z0-9]+([\-\.]{1}[a-zA-Z0-9]+)*(\.[a-zA-Z]{2,6})?(%[a-zA-Z0-9]{0,2}[0-9]{0,5})?$')

    domain = did_array[2]
    if not did_web_regex.fullmatch(domain):
        result["message"] = f"Invalid DID format. Domain name is not valid. Domain is: {domain}"
        print(result["message"])
        return result

    path = ""
    result["url"] = f"http://{domain}"

    if len(did_array) > 3:
        # Join remaining parts with "/" (same as the JS .slice(3).join("/"))
        path = "/".join(did_array[3:])
        logger.info("DID path: %s", path)

        # Path validation regex (allows a wide set of URL-safe characters)
        path_regex = re.compile(r'^[a-zA-Z0-9\-._~:/?#[\]@!$&\'()*+,;=]*$')
        if not path_regex.fullmatch(path):
            result["message"] = f"Invalid DID format. Path contains invalid characters: {path}"
            print(result["message"])
            return False

        result["url"] += "/" + path

    result["url"] += "/.well-known/did.json"
    
    result["url"] = unquote(result["url"])

    result["valid"] = True

    return result

def GetDidJson(did: str):
    did_valid = IsValidWebDid(did)

    print(f"GetDidJson - did_valid: {did_valid}", flush=True)

    if did_valid["valid"] != True:
        did_valid["statusCode"] = HTTPStatus.UNPROCESSABLE_CONTENT.value
        did_valid["detail"] = f"DID is not valid: {did_valid['message']}"
        return did_valid
        
    did_response = requests.get(did_valid["url"])   
    
    print(f"did_response: {did_response}", flush=True)

    did_response.raise_for_status()
    
    if did_response.status_code != HTTPStatus.OK.value:
        did_valid["statusCode"] = did_response.status_code
        did_valid["detail"] = f"Cannot retrieve DID document from URL: {did_valid['url']}. {did_response.text}"
        did_valid["valid"] = False
        return did_valid

    did_valid["valid"] = True
    did_valid["json"] = did_response.json()

    return did_valid
