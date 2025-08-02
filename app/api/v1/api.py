"""API v1 router configuration."""
from fastapi import APIRouter

from app.api.v1 import banks, branches

api_router = APIRouter()

api_router.include_router(banks.router, prefix="/api", tags=["banks"])
api_router.include_router(branches.router, prefix="/api", tags=["branches"])
