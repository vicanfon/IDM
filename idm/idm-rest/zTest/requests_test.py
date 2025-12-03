import os
import requests

url = "https://daps.city-ds2.transilvaniait.ro/auth/token"

current_dir = os.getcwd()
print("Current Directory:", current_dir)

cert_path = current_dir + "\\ca-chain.crt"
print (cert_path)

if not os.path.isfile(cert_path):
    raise Exception(f"CA bundle file not found at path: {cert_path}")

payload = {
    "grant_type": "client_credentials",
    "client_assertion_type": "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
    "client_assertion": """eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.ewogICJpc3MiOiAiODU6NUI6QkE6RTQ6Qjc6QkY6QkU6QjI6ODI6RUU6MkI6NDg6MjM6NEE6QTQ6
NEM6RkQ6QjI6NkE6Qzc6a2V5aWQ6NzA6RDM6NTI6QzU6MTM6NUM6MUM6RUM6OTg6OUE6MTA6RkI6
MjE6RUU6MTU6MTQ6Qzg6NEI6REM6Q0QiLAogICJzdWIiOiAiODU6NUI6QkE6RTQ6Qjc6QkY6QkU6
QjI6ODI6RUU6MkI6NDg6MjM6NEE6QTQ6NEM6RkQ6QjI6NkE6Qzc6a2V5aWQ6NzA6RDM6NTI6QzU6
MTM6NUM6MUM6RUM6OTg6OUE6MTA6RkI6MjE6RUU6MTU6MTQ6Qzg6NEI6REM6Q0QiLAogICJhdWQi
OiAiaWRzYzpJRFNfQ09OTkVDVE9SU19BTEwiLAogICJpYXQiOiAxNzYxMDcyMTg3LAogICJleHAi
OiAxNzYxMDcyNDg3LAogICJqdGkiOiAiMTc2MTA3MjE4NyIKfQ.N0JnplG4XsR0IdJTwUCHWv_WwiuOjk2CaUFm1pdlTluSuDnh-6mC5Wu50V6wfLqaXXgNDQF8JcR6
dci3pZsgQB0C6BkF-cyhsqktdlXeT6IPc2adquvUpK28Ro3MrBhoDaQMIVtNktTM_KkjHzh0tK_h
zJLeFZ3nhyinmJAXxBjHklCYdkOeNO3eh2Zfd4z1nCqfpLsxScEcqQ1ZkpvaMFuQ3Ba3H1uRopPU
_d46MwevBk547Y7IxdTlX1_FBVtJ4gk1YZ4PChDgXIT-V_MXgZf7aCD64HcIbDBWf6zX9mpfXKTc
FShJAOH2HB9TXIX6Y5k0mwa9DVFau86JEzUquEGuwl_v9A1_YsQSGEdRQM0C-1vrcrsqsWRo_-PF
U_aw52E5JXqiYYWak0SSQsXgYOTmsS8EaQcQwwuwAD04KdBQR_my-vgLToQbP0eEvwxi6wMeOC4D
P-oMVTu41bs4AU80mPIZ6rwM0336RUwIEfbU1BWuLN3j_t2obPcVmwdC""",
    "scope": "idsc:IDS_CONNECTOR_ATTRIBUTES_ALL"
}

headers = {
    "Content-Type": "application/x-www-form-urlencoded"
}

response = requests.post(url, data=payload, headers=headers, verify=cert_path)

print("Status Code:", response.status_code)
print("Response Body:", response.text)
