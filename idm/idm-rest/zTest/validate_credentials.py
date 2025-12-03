from authlib.jose import JsonWebKey, jwt
from authlib.jose.errors import JoseError

# Example public key in JWK format (replace with your actual key)
public_jwk = {
    "kty": "OKP",
    "crv": "Ed25519",
    "x":"Hsq2QXPbbsU7j6JwXstbpxGSgliI04g_fU3z2nwkuVc"  # base64url-encoded public key
    #"alg": "EdDSA",
    #"use": "sig"
}
# Your JWT token (replace with actual token)
token = "eyJhbGciOiJFZERTQSIsImtpZCI6ImRpZDp3ZWI6bG9jYWxob3N0JTNBODM3MCNrZXktMSIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJkaWQ6d2ViOmxvY2FsaG9zdCUzQTgzNzAiLCJhdWQiOiJkaWQ6d2ViOjE5Mi4xNjguMS43NCUzQTcwODM6Q3Jvd25lc3RTQSIsInN1YiI6ImRpZDp3ZWI6MTkyLjE2OC4xLjc0JTNBNzA4MzpDcm93bmVzdFNBIiwidmMiOnsiaWQiOiJodHRwOi8vb3JnLnlvdXJkYXRhc3BhY2UuY29tL2NyZWRlbnRpYWxzLzEyMzQ1IiwidHlwZSI6WyJWZXJpZmlhYmxlQ3JlZGVudGlhbCIsIk1lbWJlcnNoaXBDcmVkZW50aWFsIl0sImlzc3VlciI6eyJpZCI6ImRpZDp3ZWI6ZGF0YXNwYWNlLWlzc3VlciIsImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjp7fX0sImlzc3VhbmNlRGF0ZSI6MTc2MjQ2NTk0OSwiZXhwaXJhdGlvbkRhdGUiOjE3OTQwMDE4NTMsImNyZWRlbnRpYWxTdGF0dXMiOm51bGwsImRlc2NyaXB0aW9uIjoiRFMyIE1lbWJlcnNoaXAgQ3JlZGVudGlhbC4iLCJuYW1lIjoiQ3Jvd25lc3QgQnJvd24iLCJjcmVkZW50aWFsU3ViamVjdCI6W3siaWQiOiJkaWQ6d2ViOjE5Mi4xNjguMS43NCUzQTcwODM6Q3Jvd25lc3RTQSIsImNsYWltcyI6eyJtZW1iZXJzaGlwVHlwZSI6IkZ1bGxNZW1iZXIiLCJ3ZWJzaXRlIjoiIiwiY29udGFjdCI6ImNyb3duZXN0LmJyb3duQGNyb3duZXN0LmNvbSIsInNpbmNlIjoiMjAyNS0xMS0wNlQyMTo1MjoyOS4wOTgxMjEifX1dLCJAY29udGV4dCI6WyJodHRwczovL3d3dy53My5vcmcvMjAxOC9jcmVkZW50aWFscy92MSIsImh0dHBzOi8vdzNpZC5vcmcvc2VjdXJpdHkvc3VpdGVzL2p3cy0yMDIwL3YxIiwiaHR0cHM6Ly93d3cudzMub3JnL25zL2RpZC92MSIseyJkczItY3JlZGVudGlhbHMiOiJodHRwczovL3czaWQub3JnL2RzMi9jcmVkZW50aWFscy8iLCJtZW1iZXJzaGlwIjoiZHMyLWNyZWRlbnRpYWxzOm1lbWJlcnNoaXAiLCJtZW1iZXJzaGlwVHlwZSI6ImRzMi1jcmVkZW50aWFsczptZW1iZXJzaGlwVHlwZSIsIndlYnNpdGUiOiJkczItY3JlZGVudGlhbHM6d2Vic2l0ZSIsImNvbnRhY3QiOiJkczItY3JlZGVudGlhbHM6Y29udGFjdCIsInNpbmNlIjoiZHMyLWNyZWRlbnRpYWxzOnNpbmNlIn1dfSwiaWF0IjoxNzYyNDY1OTQ5fQ.WcUoi85ah3qMecJV6Ux8zii5L3uNAhTdySXfXfB_IFqRG1uOejIiPFY1U4qNanVa0ria5irj1wdG8quiDZ3lAg"

try:
    # Load the public key
    jwk = JsonWebKey.import_key(public_jwk)

    # Decode and verify the JWT
    claims = jwt.decode(token, key=jwk)
    claims.validate()  # Optional: validates exp, nbf, etc.

    print("JWT is valid. Claims:")
    print(claims)
except JoseError as e:
    print("JWT validation failed:", str(e))


    #{"service":[],"verificationMethod":[{"id":"did:web:localhost%3A8370#key-1","type":"JsonWebKey2020","controller":"did:web:localhost%3A8370","publicKeyMultibase":null,"publicKeyJwk":{"kty":"OKP","crv":"Ed25519","x":"Hsq2QXPbbsU7j6JwXstbpxGSgliI04g_fU3z2nwkuVc"}}],"authentication":["key-1"],"id":"did:web:localhost%3A8370","@context":["https://www.w3.org/ns/did/v1",{"@base":"did:web:localhost%3A8370"}]}