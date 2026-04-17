from typing import Annotated

from fastapi import APIRouter, Depends
from core.models.db_helper import db_helper
from core.schemas.user import UserSchema, UserAddSchema
from crud.users import get_all_users, create_user
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(
    tags=["Users"]
)

@router.get("/", response_model=list[UserSchema])
async def get_users(
        session: Annotated[AsyncSession, Depends(db_helper.get_session)]
):
    users = await get_all_users(
        session=session,
    )
    return users


@router.post("/", response_model=UserSchema)
async def get_users(
        payload: UserAddSchema,
        session: Annotated[AsyncSession, Depends(db_helper.get_session)]
):
    user = await create_user(
        payload,
        session,
    )
    return user
    # return {
    #     "message": "success",
    #     "user": user,
    # }
