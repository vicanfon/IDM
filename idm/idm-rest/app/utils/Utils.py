from http import HTTPStatus
import json
import traceback

from bson import ObjectId
from datetime import datetime
from fastapi import HTTPException, status

from keycloak.exceptions import KeycloakConnectionError, KeycloakAuthenticationError
from keycloak.exceptions import KeycloakPostError, KeycloakPutError, KeycloakDeleteError

from requests.exceptions import HTTPError, ConnectionError

from ..utils import Constants

def raise_html_exception(ex: Exception):
    # traceback.print_exc() 
    # print("Error: " + str(e))
    raise ex


class JSONEncoder(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, ObjectId):
            return str(o)
        if isinstance(o, datetime):
            return o.isoformat()
        return json.JSONEncoder.default(self, o)


def fastapi_encode(value):
    return json.loads(JSONEncoder().encode(value))


def handle_exception(ex: Exception):
    try:
        print(f"Type of variable: ", type(ex), flush=True)
        print(f"Error: ", str(ex), flush=True)
        #print(str(ex))
        # traceback.print_exc()
        
        raise ex
    
    except HTTPException as ex:
        raise ex
    
    except KeycloakAuthenticationError as ex:
        print(f"Type of variable: {type(ex)}")
        print(f"Error: {ex.error_message}")
        
        if isinstance(ex.error_message, str):
            details = ex.error_message
        else:
            details = json.loads(ex.error_message.decode(Constants.UTF_8)) # "Invalid authentication credentials",

        print(f"details: {str(details)}")

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=details,
            headers={"WWW-Authenticate": "Bearer"})

    except KeycloakConnectionError as ex:
        print(f"Type of variable: {type(ex)}")
        print(f"Error: {ex.error_message}")

        if isinstance(ex.error_message, str):
            details = ex.error_message
        else:
            details = json.loads(ex.error_message.decode(Constants.UTF_8)),
        
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=details,
            #detail=ex.error_message.decode(UTF_8), # "Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"})

    except KeycloakPutError as ex:
        print(f"Type of variable: {type(ex)}")
        print(f"Error: {ex.error_message}")
        raise HTTPException(
            status_code=ex.response_code,
            detail=ex.error_message.decode(Constants.UTF_8))

    except KeycloakPostError as ex:
        print(f"Type of variable: {type(ex)}")
        print(f"Error: {ex.error_message}")
        raise HTTPException(
            status_code=ex.response_code,
            #detail=json.loads(ex.error_message.decode(UTF_8)))
            detail=ex.error_message.decode(Constants.UTF_8))
    
    except KeycloakDeleteError as ex:
        print(f"Type of variable: {type(ex)}")
        print(f"Error: {ex.error_message}")
        raise HTTPException(
            status_code=ex.response_code,
            #detail=json.loads(ex.error_message.decode(UTF_8)))
            detail=ex.error_message.decode(Constants.UTF_8))

    except ConnectionError  as ex:
        print(f"ConnectionError Type: {type(ex)}", flush=True)
        print(f"ex.args - type: {type(ex.args)} - Length: {len(ex.args)}", flush=True)
        for item in ex.args:
            print(f"Item - type: {type(item)} - value: {str(item)}", flush=True)

        detail_msg = None
        if len(ex.args) >0:
            detail_msg = str(ex.args[0])
        else:
            detail_msg = "Unexpected Connection error occurred. "  + str(ex.args)

        raise HTTPException(
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR.value,
            detail=str(detail_msg))

    except HTTPError as ex:
        print(f"HTTPError Type: {type(ex)}")
        print(f"ex.args - type: {type(ex.args)} - Length: {len(ex.args)}", flush=True)
        for item in ex.args:
            print(f"Item - type: {type(item)} - value: {str(item)}", flush=True)
        
        detail_msg = None
        if len(ex.args) > 0:
             detail_msg = str(ex.args[0])
        else:
             detail_msg = "Unexpected error occurred. " + str(ex.args)

        raise HTTPException(
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR.value,
            detail=detail_msg)
    
    except Exception as ex:
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(ex.args[0]))
