from ..api_v1.users import router as users_router
from fastapi import APIRouter
from core.config import settings

router = APIRouter()

router.include_router(
    users_router,
    prefix=settings.api_prefix.v1.users
)

