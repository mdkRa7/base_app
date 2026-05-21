from fastapi import APIRouter
from core.config import settings
from fastapi.security import HTTPBearer

from .users import router as user_router
from .auth import router as auth_router
from .messages import router as messages_router
from .service import router as service_routers
from fastapi import Depends

http_bearer = HTTPBearer(auto_error=False)


router = APIRouter(
    prefix=settings.api_prefix.v1.prefix,
    dependencies=[Depends(http_bearer)],
)

router.include_router(
    auth_router,
)
router.include_router(
    user_router,
)
router.include_router(
    messages_router,
)
router.include_router(
    service_routers,
)
