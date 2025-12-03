import datetime

from fastapi import FastAPI  # , Body, APIRouter, Depends
from fastapi.middleware.cors import CORSMiddleware

from .routers import Dataspaces
from .routers import Authentication
from .routers import Configurations
from .routers import Participants
from .routers import Issuer
from .routers import Collaboration
from .routers import Organizations
from .routers import Credentials
from .routers import MembershipRequest
from .routers import Catalogs
from .routers import Tags
from .routers import SeedData
from .routers import UploadFiles

app = FastAPI(
    title="DSS API",
    description="API used to store the data and authenticate through Keycloak.",
    version="1.1.0",
    redoc_url="/idm-api/redoc",
    docs_url="/idm-api/docs",
    openapi_url="/idm-api/openapi.json"
)

origins = [
    "http://localhost",
    "http://localhost:48086",
    "http://localhost:3000",
    "http://192.168.50.231:48086",
    "http://localhost:3333"
    "http://localhost:5173"
]

print(origins)

# Add middleware with basic config
app.add_middleware(
    CORSMiddleware,
    # allow_origins=origins,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(Authentication.router)
app.include_router(Credentials.router)
app.include_router(Configurations.router)
app.include_router(Collaboration.router)
app.include_router(Dataspaces.router)
app.include_router(Issuer.router)
app.include_router(Organizations.router)
app.include_router(Participants.router)
app.include_router(MembershipRequest.router)
app.include_router(Catalogs.router)
app.include_router(Tags.router)
app.include_router(SeedData.router)
app.include_router(UploadFiles.router)


@app.get("/")
async def root():
    return {"message": "Hello World!", "date": datetime.datetime.now().isoformat()}


@app.get("/idm-api/")
async def dss_api():
    return {"message": "Hello World!", "date": datetime.datetime.now().isoformat()}

    
@app.post("/api/v1/product/nameAndShortNameOrg")
async def app_list():
    
    return [{"shortname": "IDM"}]
    
