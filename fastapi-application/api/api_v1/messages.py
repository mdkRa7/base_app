from typing import Annotated

from fastapi import APIRouter, Depends
from core.config import settings
from core.models import User
from .fastapi_users import get_current_active_user, get_current_active_super_user
from core.schemas.user import UserRead

router = APIRouter(prefix=settings.api_prefix.v1.messages, tags=["Messages"])


@router.get("")
async def get_current_user(
    cur_user: Annotated[User, Depends(get_current_active_user)],
):
    return {
        "messsage": ["m1", "m2", "m3"],
        "user": UserRead.model_validate(cur_user),
    }


@router.get("/error")
async def error_might_throw_away(
    raise_error: bool = False,
):
    if raise_error:
        1 / 0
        UserRead.model_validate("dd")
    return {"ok"}


@router.get("/secret")
async def get_current_super_user(
    cur_super_user: Annotated[User, Depends(get_current_active_super_user)],
):
    return {
        "messsage": ["secret-m1", "secret-m2", "secret-m3", "secret-m4"],
        "user": UserRead.model_validate(cur_super_user),
    }
