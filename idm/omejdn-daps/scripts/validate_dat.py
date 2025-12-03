#!/usr/bin/env python3
"""
DAT (Dynamic Attribute Token) Validator for Omejdn-DAPS

This script demonstrates how to validate a DAT token issued by Omejdn-DAPS.
It verifies the token's signature, expiration, and required claims.
"""

import json
import sys
import requests
from jose import jwt
from jose.exceptions import JWTError, ExpiredSignatureError, JWTClaimsError
from jose.utils import base64url_decode
from datetime import datetime
import base64

# Configuration - Update these values according to your DAPS setup
DAPS_ISSUER = "http://localhost/auth" # "https://194.177.207.37:8443"
DAPS_WELL_KNOWN = f"{DAPS_ISSUER}/.well-known/oauth-authorization-server"  # OAuth 2.0 Metadata endpoint
REQUIRED_SCOPES = ["idsc:IDS_CONNECTOR_ATTRIBUTES_ALL"]
REQUIRED_AUDIENCE = ["idsc:IDS_CONNECTORS_ALL"]  # Updated to match token audience

def get_jwks_uri():
    """Get the JWKS URI from the OAuth 2.0 metadata endpoint."""
    metadata_url = f"{DAPS_WELL_KNOWN}"
    print(f"Fetching OAuth 2.0 metadata from: {metadata_url}")
    
    try:
        response = requests.get(metadata_url, timeout=15)
        response.raise_for_status()
        metadata = response.json()
        
        if 'jwks_uri' not in metadata:
            print("Error: No 'jwks_uri' found in metadata")
            print("Available keys in metadata:", ", ".join(metadata.keys()))
            sys.exit(1)
            
        jwks_uri = metadata['jwks_uri']
        print(f"Found JWKS URI: {jwks_uri}")
        return jwks_uri
        
    except requests.RequestException as e:
        print(f"Error fetching metadata: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response status: {e.response.status_code}")
            print(f"Response body: {e.response.text}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error parsing metadata response: {e}")
        print(f"Response content: {response.text}")
        sys.exit(1)

def get_jwks():
    """Retrieve the JWKS (JSON Web Key Set) from the DAPS server."""
    jwks_uri = get_jwks_uri()
    print(f"\nAttempting to fetch JWKS from: {jwks_uri}")
    
    try:
        response = requests.get(jwks_uri, timeout=5)
        response.raise_for_status()
        jwks_data = response.json()
        
        # Some JWKS endpoints return the keys directly, others wrap them in a 'keys' array
        if 'keys' in jwks_data:
            keys = jwks_data['keys']
        else:
            # If the response is an array, use it directly
            if isinstance(jwks_data, list):
                keys = jwks_data
            else:
                # Otherwise, assume the response is a single key
                keys = [jwks_data]
                
        if not keys:
            print("Error: No keys found in JWKS response")
            sys.exit(1)
            
        print(f"Found {len(keys)} key(s) in JWKS")
        for i, key in enumerate(keys, 1):
            print(f"Key {i} ID (kid): {key.get('kid', 'not specified')}")
            print(f"Key type (kty): {key.get('kty', 'not specified')}")
            print(f"Algorithm (alg): {key.get('alg', 'not specified')}")
            print()
            
        return {'keys': keys if isinstance(keys, list) else [keys]}
        
    except requests.RequestException as e:
        print(f"Error fetching JWKS: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response status: {e.response.status_code}")
            print(f"Response body: {e.response.text}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error parsing JWKS response: {e}")
        print(f"Response content: {response.text}")
        sys.exit(1)

def validate_dat(token):
    """
    Validate a DAT token.
    
    Args:
        token (str): The JWT token to validate
        
    Returns:
        dict: The decoded token payload if valid, None otherwise
    """
    try:
        # Get the JWKS from DAPS
        jwks = get_jwks()
        
        # Get the unverified header to check the key ID (kid)
        header = jwt.get_unverified_header(token)
        key_id = header.get('kid')
        
        if not key_id:
            print("Error: No 'kid' found in token header")
            return None
            
        print(f"\nFound key ID in token: {key_id}")
        print("Available keys in JWKS:", ", ".join([k.get('kid', 'no-kid') for k in jwks.get('keys', [])]))
        
        # Check if the key exists in JWKS
        key = None
        for k in jwks.get('keys', []):
            if k.get('kid') == key_id:
                key = k
                break
                
        if not key:
            print(f"Error: Key ID {key_id} not found in JWKS")
            return None
            
        print(f"Found matching key in JWKS: {json.dumps(key, indent=2)}")
        
        # Verify the token
        payload = jwt.decode(
            token,
            jwks,
            algorithms=['RS256'],
            issuer=DAPS_ISSUER,
            audience=None,  # We'll validate audience manually
            options={
                'verify_aud': False,  # Disable built-in audience validation
                'verify_iss': True,
                'verify_exp': True,
                'verify_nbf': True,
                'verify_iat': True,
                'verify_signature': True
            }
        )
        
        # Manually validate audience
        if 'aud' not in payload:
            print("Error: No 'aud' claim found in token")
            return None
            
        # Handle both string and array audiences
        token_audiences = [payload['aud']] if isinstance(payload['aud'], str) else payload['aud']
        
        # Check if any of the required audiences are in the token's audiences
        if not any(aud in token_audiences for aud in REQUIRED_AUDIENCE):
            print(f"Error: Missing required audience. Required one of: {REQUIRED_AUDIENCE}, Found: {token_audiences}")
            return None
        
        # Check required scopes
        if 'scope' not in payload:
            print("Error: No 'scope' claim found in token")
            return None
            
        token_scopes = payload['scope'].split()
        if not all(scope in token_scopes for scope in REQUIRED_SCOPES):
            print(f"Error: Missing required scopes. Required: {REQUIRED_SCOPES}, Found: {token_scopes}")
            return None
            
        return payload
        
    except ExpiredSignatureError:
        print("Error: Token has expired")
    except JWTClaimsError as e:
        print(f"Error: Invalid token claims - {e}")
    except JWTError as e:
        print(f"Error: Token validation failed - {e}")
        import traceback
        traceback.print_exc()
    except Exception as e:
        print(f"Unexpected error: {e}")
        import traceback
        traceback.print_exc()
    
    return None

def pretty_print_token(token):
    """Print the token header and payload in a readable format."""
    try:
        # Split the token into its components
        parts = token.split('.')
        if len(parts) != 3:
            print("Error: Invalid token format")
            return
            
        # Decode and print header
        header = json.loads(base64.urlsafe_b64decode(parts[0] + '==').decode('utf-8'))
        print("\n=== TOKEN HEADER ===")
        print(json.dumps(header, indent=2))
        
        # Decode and print payload
        payload = json.loads(base64.urlsafe_b64decode(parts[1] + '==').decode('utf-8'))
        print("\n=== TOKEN PAYLOAD ===")
        print(json.dumps(payload, indent=2))
        
        # Print token expiration time in human-readable format
        if 'exp' in payload:
            exp_time = datetime.fromtimestamp(payload['exp'])
            print(f"\nToken expires at: {exp_time} (UTC)")
            
    except Exception as e:
        print(f"Error decoding token: {e}")

def main():
    """Main function to run the DAT validation."""
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <DAT_TOKEN>")
        print("\nYou can get a DAT token by running: ./scripts/test.sh ICE")
        sys.exit(1)
        
    token = sys.argv[1]
    
    print("=== DAT Token Validator ===\n")
    print("Token to validate:", token[:50] + "..." if len(token) > 50 else token)
    
    # Print token details
    pretty_print_token(token)
    
    print("\n=== Validating Token ===")
    payload = validate_dat(token)
    
    if payload:
        print("\nToken is VALID")
        print("\n=== Token Claims ===")
        for key, value in payload.items():
            print(f"{key}: {value}")
    else:
        print("\nToken is INVALID")
        sys.exit(1)

if __name__ == "__main__":
    main()
