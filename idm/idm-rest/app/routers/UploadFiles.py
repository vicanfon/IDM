from minio.error import S3Error
from minio.commonconfig import Tags

from typing import Optional

from fastapi import APIRouter, UploadFile, File
from fastapi import HTTPException, status
from fastapi.responses import StreamingResponse, FileResponse


from urllib3.response import HTTPResponse

from ..components import MinioDataAccess, MongoDataAccess
from ..models.UploadFilesModels import DocumentRequestModel

from ..utils.Constants import MongoCollections
from ..utils.Utils import raise_html_exception

COLLECTION_NAME = MongoCollections.DATASPACES.value
print("COLLECTION_NAME  - ", COLLECTION_NAME)


router = APIRouter(
    prefix="/idm-api/upload-files",
    tags=["upload-files"],
    # dependencies=[Depends(get_token_header)],
    responses={404: {"description": "Not found"}},
)


@router.get("/")
#def test_auth(id_token: KeycloakIDToken=Security(auth.required)):
def test(): 
   return dict(message=f"Upload Files - Hello world!!")


@router.post("/upload/{dataspace_id}")
async def upload_file(dataspace_id: str, file: UploadFile = File(...)):
    parsed_entities = []

    try:
        # Create a client with the MinIO server playground, its access key and secret key.
        client = MinioDataAccess.get_client()

        coll = MongoDataAccess.get_db_collection(COLLECTION_NAME)
    
        # The file to upload, change this path if needed
        # source_file = file.filename
        destination_file = file.filename

        # The destination bucket and filename on the MinIO server
        bucket_name = dataspace_id
        
        # Make the bucket if it doesn't exist.
        found = client.bucket_exists(bucket_name)
        if not found:
            client.make_bucket(bucket_name)
            print("Created bucket", bucket_name)
        else:
            print("Bucket", bucket_name, "already exists")
        
        result = client.put_object(bucket_name, destination_file, file.file, file.size, content_type=file.content_type)

        print("Result is: ", result)
        
        return result

    except Exception as e:
        print("ERROR when upload_file: ", str(e))
        raise_html_exception(e)
    finally:
        MongoDataAccess.close_connection(coll)


@router.get("/list/{dataspace_id}")
async def list_files(dataspace_id: str):
    result = list()
    try:
        # Create a client with the MinIO server playground, its access key and secret key.
        client = MinioDataAccess.get_client()
    
        # The destination bucket and filename on the MinIO server
        bucket_name = dataspace_id
        
        # Make the bucket if it doesn't exist.
        print("list_files - bucket_name: ", bucket_name)
        found = client.bucket_exists(bucket_name)
        if not found:
            print("bucket_name not found: ", bucket_name)
            # There are NO files if the bucket does not exist
            return []
        
        objects = client.list_objects(bucket_name)
        
        for obj in objects:
            # print(obj.object_name, obj.size, obj.last_modified)
            tag_list = client.get_object_tags(bucket_name, obj.object_name)
            public = False
            if tag_list is not None and "public" in tag_list:
                if tag_list["public"].lower() == "true":
                    public = True
            
            result.append(
                {
                    "objectName":obj.object_name, 
                    "size":obj.size, 
                    "lastModified":obj.last_modified, 
                    "contentType":obj.content_type,
                    "public": public
                 })

        return result

    except Exception as e:
        print("ERROR when Getting docuemnts: ", str(e))
        raise_html_exception(e)


@router.get("/public/{dataspace_id}")
async def public_files(dataspace_id: str):
    result = list()
    try:
        # Create a client with the MinIO server playground, its access key and secret key.
        client = MinioDataAccess.get_client()
    
        # The destination bucket and filename on the MinIO server
        bucket_name = dataspace_id
        
        # Make the bucket if it doesn't exist.
        print("list_files - bucket_name: ", bucket_name)
        found = client.bucket_exists(bucket_name)
        if not found:
            print("bucket_name not found: ", bucket_name)
            # There are NO files if the bucket does not exist
            return []
        
        objects = client.list_objects(bucket_name)
        
        for obj in objects:
            # print(obj.object_name, obj.size, obj.last_modified)
            tag_list = client.get_object_tags(bucket_name, obj.object_name)
            if tag_list is not None and "public" in tag_list and tag_list["public"].lower() == "true":
                result.append({
                    "objectName": obj.object_name,
                    "size": obj.size,
                    "lastModified": obj.last_modified,
                    "contentType": obj.content_type,
                    "public": True
                    })

        return result

    except Exception as e:
        print("ERROR when Getting docuemnts: ", str(e))
        raise_html_exception(e)


@router.post("/remove")
async def remove_file(entity: DocumentRequestModel):
    result = dict()
    try:
        result = { "result": False, "message": "" }

        # Create a client with the MinIO server playground, its access key and secret key.
        client = MinioDataAccess.get_client()
    
        bucket_name = entity.dataspace_id
        # Make the bucket if it doesn't exist.
        print("list_files - bucket_name: ", bucket_name)
        found = client.bucket_exists(bucket_name)
        if not found:
            print("bucket_name not found: ", bucket_name)
            result["message"] = "The dataspaces container does not exist."
            return result
        
        client.remove_object(bucket_name, entity.object_name)
        
        result["result"] = True
        result["message"] = "File removed successfully"

        return result

    except Exception as e:
        print("ERROR when Getting documents: ", str(e))
        raise_html_exception(e)


@router.get("/download/{dataspace_id}/{object_name}")
async def download_file(dataspace_id: str, object_name: str):
    response: Optional[HTTPResponse]

    response = None
    try:
        
        # Create a client with the MinIO server playground, its access key and secret key.
        client = MinioDataAccess.get_client()

        bucket_name = dataspace_id
        # Make the bucket if it doesn't exist.
        print("download_file - bucket_name: ", bucket_name)
        found = client.bucket_exists(bucket_name)
        
        if not found:
            print("bucket_name not found: ", bucket_name)
            raise HTTPException(
                status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail = "The dataspaces container does not exist.")

        result = client.stat_object(bucket_name, object_name)
        # print("download_file - content_type: ", result.content_type)
        # Read data from response.
        response = client.get_object(bucket_name, object_name)
        
        headers = {
            "Content-Disposition": f"attachment; filename={object_name}"
        }
        
        return StreamingResponse(response, status_code=status.HTTP_200_OK, headers=headers, media_type=result.content_type)
    
    except Exception as e:
        print("ERROR when Getting documents: ", str(e))
        raise_html_exception(e)
    finally:
        if response is not None:
            response.close()
            response.release_conn()


# def iterfile():  # (1)
#     with open(some_file_path, mode="rb") as file_like:  # (2)
#         yield from file_like  # (3)


@router.post("/update/tags/{dataspace_id}")
async def upload_file_tags(dataspace_id: str, tag_list: dict):
    
    result = dict()
    try:
        result = { "success": False, "message": "" }
        # Create a client with the MinIO server playground, its access key and secret key.
        client = MinioDataAccess.get_client()

        # The destination bucket and filename on the MinIO server
        bucket_name = dataspace_id
        
        # Make the bucket if it doesn't exist.
        found = client.bucket_exists(bucket_name)
        if not found:
            print("bucket_name not found: ", bucket_name)
            result["message"] = "The dataspaces container does not exist."
            return result
        
        # Define tags
        tags = Tags()
        for key, value in tag_list.items():
            if (key == "tags"):
                tags[key] = '-:-'.join(map(str, value))
            else:
                tags[key] = str(value). replace(",", "-:-")
            
            # check_key(key)
            # check_value(tags[key])

        print("Tag List: ", tags)

        print("Deleting previous tags...")
        client.delete_object_tags(bucket_name, tag_list["fileName"])

        print("Setting new tags...")
        client.set_object_tags(bucket_name, tag_list["fileName"], tags)    
        
        result["success"] = True
        result["message"] = "The metadata has been updated."
        print("Result is: ", result)
        
        return result

    except Exception as e:
        print("ERROR when upload_file: ", str(e))
        raise_html_exception(e)


@router.get("/get/tags/{dataspace_id}/{file_name}")
async def get_file_tags(dataspace_id: str, file_name: str):
    
    tag_list = dict()
    try:
        
        # Create a client with the MinIO server playground, its access key and secret key.
        client = MinioDataAccess.get_client()

        # The destination bucket and filename on the MinIO server
        bucket_name = dataspace_id
        
        tag_list = client.get_object_tags(bucket_name, file_name)
        print(tag_list)
        
    except Exception as e:
        print(f"ERROR when Getting Tag Lists for {file_name}: ", str(e))
        raise_html_exception(e)

    return tag_list


# import re

# # Constants (you can adjust these as needed)
# MAX_KEY_LENGTH = 128
# MAX_VALUE_LENGTH = 256

# # Custom error classes
# class InvalidTagKeyError(Exception):
#     pass

# class InvalidTagValueError(Exception):
#     pass

# # Regex pattern
# valid_tag_key_value = re.compile(r'^[a-zA-Z0-9\-+\-._:/@ =]+$')

# def check_key(key: str):
#     if len(key) == 0:
#         # raise InvalidTagKeyError("Tag key cannot be empty")
#         print ("Tag key cannot be empty", key)

#     if len(key) > MAX_KEY_LENGTH or not valid_tag_key_value.match(key):
#         #raise InvalidTagKeyError("Invalid tag key format or length")
#         print("Invalid tag key format or length", key)

# def check_value(value: str):
#     if value:
#         if len(value) > MAX_VALUE_LENGTH or not valid_tag_key_value.match(value):
#             #raise InvalidTagValueError("Invalid tag value format or length")
#             print("Invalid tag value format or length", value)
