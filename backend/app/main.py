from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Any, Dict
from .models import database
from . import routes_auth

app = FastAPI(
    title="JJDev",
    description="JJDev API documentation",
    version="1.0.0",
    docs_url="/docs",
    redoc_url=None,
    openapi_url="/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include authentication routes
app.include_router(routes_auth.router, prefix="/auth", tags=["auth"])

# Create tables on startup
@app.on_event("startup")
def on_startup():
    from .models.user import Base as UserBase
    UserBase.metadata.create_all(bind=database.engine)

# Ping request schema
class PingRequest(BaseModel):
    ping: str

# Pong response schema
class PongResponse(BaseModel):
    pong: bool
    data: Any

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ping", response_model=PongResponse)
async def ping(payload: PingRequest):
    return PongResponse(pong=True, data=payload.dict())
