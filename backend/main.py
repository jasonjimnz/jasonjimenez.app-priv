from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Any, Dict


app = FastAPI(
    title="JJDev",
    description="JJDev API documentation",
    version="1.0.0",
    docs_url="/docs" if True else None,  # Set to None to disable Swagger UI
    redoc_url=None,
    openapi_url="/openapi.json" if True else None
)


# Ping request schema
class PingRequest(BaseModel):
    ping: str

# Pong response schema
class PongResponse(BaseModel):
    pong: bool
    data: Any

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ping", response_model=PongResponse)
async def ping(payload: PingRequest):
    return PongResponse(pong=True, data=payload.dict())
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Any, Dict


app = FastAPI(
    title="JJDev",
    description="JJDev API documentation",
    version="1.0.0",
    docs_url="/docs" if True else None,  # Set to None to disable Swagger UI
    redoc_url=None,
    openapi_url="/openapi.json" if True else None
)



# Ping request schema
class PingRequest(BaseModel):
    ping: str

# Pong response schema
class PongResponse(BaseModel):
    pong: bool
    data: Any

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}



@app.post("/ping", response_model=PongResponse)
async def ping(payload: PingRequest):
    return PongResponse(pong=True, data=payload.dict())
