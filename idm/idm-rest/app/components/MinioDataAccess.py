import os 

from minio import Minio

ACCESS_KEY = os.getenv("MINIO_ROOT_USER", "miniousername")
SECRET_KEY = os.getenv("MINIO_ROOT_PASSWORD", "miniopassword")
MINIO_SERVER = os.getenv("MINIO_SERVER", "localhost:9000")

def get_client() -> Minio:
    
    print("ACCESS_KEY       - ", ACCESS_KEY)
    print("SECRET_KEY       - ", SECRET_KEY)
    print("MINIO_SERVER     - ", MINIO_SERVER)

    return Minio(
            MINIO_SERVER,            # Endpoint
            access_key=ACCESS_KEY, # Access Key
            secret_key=SECRET_KEY, # Secret Key
            secure=False,
            cert_check= False
        )
