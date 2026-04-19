from fastapi import APIRouter
from core.config import settings
from api.dependencies.authentication.fastapi_users_router import fastapi_users

router = APIRouter(
    prefix=settings.api_prefix.v1.auth,
    tags=["Auth"],
)
