from .auth import router as auth_router
from fastapi import APIRouter
from core.config import settings

router = APIRouter(prefix=settings.api_prefix.v1.prefix)

router.include_router(
    auth_router,
    prefix=settings.api_prefix.v1.users,
)
