from fastapi import APIRouter
from core.config import settings
from api.api_v1 import router as router_v1
from api.webhooks import webhooks_router as webhooks_router

router = APIRouter(prefix=settings.api_prefix.prefix)

router.include_router(
    router_v1,
)
# router.include_router(
#     webhooks_router,
# )
