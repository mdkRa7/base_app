from fastapi import APIRouter
from .fastapi_users import fastapi_users
from core.config import settings
from core.schemas.user import UserRead, UserUpdate

router = APIRouter(
    prefix=settings.api_prefix.v1.users,
    tags=["Users"],
)

# /me
# /{id}
router.include_router(
    fastapi_users.get_users_router(UserRead, UserUpdate),
)
