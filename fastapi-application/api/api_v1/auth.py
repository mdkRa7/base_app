from fastapi import APIRouter
from core.config import settings
from .fastapi_users import fastapi_users
from api.dependencies.authentication.backend import authentication_backend

router = APIRouter(
    prefix=settings.api_prefix.v1.auth,
    tags=["Auth"],
)

router.include_router(
    fastapi_users.get_auth_router(authentication_backend),
)
