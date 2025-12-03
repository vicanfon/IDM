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

echo "OPENID - $OPENID"
echo "TOKEN_EP - $TOKEN_EP"
echo "ISSUER - $ISSUER"

if [ -z "${TOKEN_EP:-}" ] || [ "$TOKEN_EP" = "null" ]; then
  echo "Failed to discover token_endpoint from $DAPS_BASE/.well-known/oauth-authorization-server/auth"; exit 1
fi

echo "Discovery endpoints ok"

# ===== Helper: make a private_key_jwt assertion for a given audience =====
make_assertion() {
  python3 - "$CLIENT_ID" "$1" "$ID_KEY_PATH" <<'PY'
import sys, time, pathlib, jwt
cid, aud, key_path = sys.argv[1], sys.argv[2], sys.argv[3]
key = pathlib.Path(key_path).read_text()
now = int(time.time())
claims = {"iss": cid, "sub": cid, "aud": aud, "iat": now, "exp": now + 300, "jti": str(now)}
print(jwt.encode(claims, key, algorithm="RS256"))
PY
}

# ===== Try audiences in this order =====
AUDS=("idsc:IDS_CONNECTORS_ALL")
RESP=""
USED_AUD=""

for AUD in "${AUDS[@]}"; do
  ASSERTION="$(make_assertion "$AUD")"
  echo "ASSERTION: $ASSERTION"
  RESP="$(curl --cacert "$CABUNDLE" -sk -X POST "$TOKEN_EP" \
    -H 'content-type: application/x-www-form-urlencoded' \
    --data-urlencode grant_type=client_credentials \
    --data-urlencode client_assertion_type=urn:ietf:params:oauth:client-assertion-type:jwt-bearer \
    --data-urlencode client_assertion="$ASSERTION" \
    --data-urlencode scope="$SCOPE")"

  echo "$RESP"

  if jq -e '.access_token' >/dev/null 2>&1 <<<"$RESP"; then
    USED_AUD="$AUD"
    break
  fi
done

# ===== Output / diagnostics =====
if [ -n "$USED_AUD" ]; then
  echo "$RESP" | jq .
  echo
  echo "[i] Used audience: $USED_AUD"
  echo "[i] Decoded DAT payload:"
  jq -r '.access_token' <<<"$RESP" | python3 - <<'PY'
import sys, json, base64
tok = sys.stdin.read().strip()
if not tok: sys.exit(0)
payload = tok.split('.')[1]
payload += '=' * (-len(payload) % 4)
print(json.dumps(json.loads(base64.urlsafe_b64decode(payload)), indent=2))
PY
  exit 0
fi

echo "[!] Failed to obtain DAT. Last response:"
echo "$RESP" | jq .
exit 1
