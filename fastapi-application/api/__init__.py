from fastapi import APIRouter
from core.config import settings
from api.api_v1 import router as router_v1

router = APIRouter(prefix=settings.api_prefix.prefix)

router.include_router(
    router_v1,
)
