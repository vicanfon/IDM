#!/usr/bin/env bash
set -euo pipefail

# ===== Inputs (override via env) =====
: "${DAPS_BASE:=https://daps.city-ds2.transilvaniait.ro}"
: "${CLIENT_ID:=85:5B:BA:E4:B7:BF:BE:B2:82:EE:2B:48:23:4A:A4:4C:FD:B2:6A:C7:keyid:70:D3:52:C5:13:5C:1C:EC:98:9A:10:FB:21:EE:15:14:C8:4B:DC:CD}"
: "${ID_KEY_PATH:=connector-identity.key}"
: "${SCOPE:=idsc:IDS_CONNECTOR_ATTRIBUTES_ALL}"
: "${CABUNDLE:=ca-chain.crt}"

echo "Inputs finished"

# ===== Preflight =====
command -v jq >/dev/null || { echo "jq required"; exit 1; }
command -v python3 >/dev/null || { echo "Python3 required"; exit 1; }
python3 -c 'import jwt' >/dev/null 2>&1 || { echo "PyJWT required (pip install pyjwt)"; exit 1; }

echo "Preflight finished"

# Build CA bundle if missing
if [ ! -f "$CABUNDLE" ]; then
  cat pki/root/root.crt pki/subca/subca.crt > "$CABUNDLE"
fi

echo "CA bundle built"
echo "   $CABUNDLE"
echo "   $DAPS_BASE"

# ===== Discover endpoints =====
OPENID="$(curl --cacert "$CABUNDLE" -s "$DAPS_BASE/.well-known/oauth-authorization-server/auth")"
TOKEN_EP="$(printf '%s' "$OPENID" | jq -r '.token_endpoint')"
ISSUER="$(printf '%s' "$OPENID" | jq -r '.issuer')"

echo "OPENID:    $OPENID"
echo "TOKEN_EP:  $TOKEN_EP"
echo "ISSUER:    $ISSUER"

if [ -z "${TOKEN_EP:-}" ] || [ "$TOKEN_EP" = "null" ]; then
  echo "Failed to discover token_endpoint from $DAPS_BASE/.well-known/oauth-authorization-server/auth"; exit 1
fi

echo "Discovery endpoints ok"

# ===== Helper: make a private_key_jwt assertion for a given audience =====
# Base64URL encode function (RFC 7515)
base64url_encode() {
  base64 | tr '+/' '-_' | tr -d '='
}

make_assertion() {
  local cid="$CLIENT_ID"
  local aud="$1"
  local key_path="$ID_KEY_PATH"
  local now=$(date +%s)
  local exp=$((now + 300))
  
  # Create JWT header
  local header='{"alg":"RS256","typ":"JWT"}'
  local header_encoded=$(echo -n "$header" | base64url_encode)
  
  # Create JWT payload
  local payload=$(cat <<EOF
{
  "iss": "$cid",
  "sub": "$cid",
  "aud": "$aud",
  "iat": $now,
  "exp": $exp,
  "jti": "$now"
}
EOF
)
  local payload_encoded=$(echo -n "$payload" | base64url_encode)
  
  # Create signature input
  local signature_input="${header_encoded}.${payload_encoded}"
  
  # Sign with RS256 (SHA256 with RSA)
  local signature=$(echo -n "$signature_input" | openssl dgst -sha256 -sign "$key_path" | base64url_encode)
  
  # Output complete JWT
  echo "${signature_input}.${signature}"
}

# ===== Try audiences in this order =====
AUDS=("idsc:IDS_CONNECTORS_ALL")
RESP=""
USED_AUD=""

for AUD in "${AUDS[@]}"; do
  
  ASSERTION="$(make_assertion "$AUD")"
  echo "ASSERTION: - $ASSERTION"
  echo "TOKEN_EP - $TOKEN_EP"

done
