import os
# file_uploader.py MinIO Python SDK example
from minio import Minio
from minio.error import S3Error

ACCESS_KEY = os.getenv("ROOT_USER", "miniousername")
SECRET_KEY = os.getenv("MINIO_ROOT_PASSWORD", "miniopassword")
MINIO_SERVER = os.getenv("MINIO_SERVER", "localhost:9000")


def main():
    # Create a client with the MinIO server playground, its access key
    # and secret key.
    client = Minio(
        MINIO_SERVER,            # Endpoint
        access_key=ACCESS_KEY, # Access Key
        secret_key=SECRET_KEY, # Secret Key
        secure=False,
        cert_check= False
    )

    # The file to upload, change this path if needed
    source_file = ("test-file.txt")

    # The destination bucket and filename on the MinIO server
    bucket_name = "python-test-bucket"
    destination_file = "my-test-file.txt"
    
    # List all buckets
    buckets = client.list_buckets()
    for bucket in buckets:
        print(bucket.name, bucket.creation_date)

    # Make the bucket if it doesn't exist.
    found = client.bucket_exists(bucket_name)
    if not found:
        client.make_bucket(bucket_name)
        print("Created bucket", bucket_name)
    else:
        print("Bucket", bucket_name, "already exists")

    
    # Upload the file, renaming it in the process
    client.fput_object(bucket_name, destination_file, source_file)
    print(
        source_file, "successfully uploaded as object",
        destination_file, "to bucket", bucket_name,
    )

    #fget_object(bucket_name, object_name, file_path, request_headers, sse, version_id, extra_query_params)
    # Download the file back to a different location
    downloaded_file = "downloaded-test-file.txt"
    client.fget_object(bucket_name, destination_file, file_path=downloaded_file)


if __name__ == "__main__":
    try:
        main()
    except S3Error as exc:
        print("error occurred.", exc)
