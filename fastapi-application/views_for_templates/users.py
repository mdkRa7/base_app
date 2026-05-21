from typing import Annotated

from crud.users import get_all_users
from fastapi import APIRouter,Request, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from core.models.db_helper import db_helper
from utils.templates import templates

router = APIRouter(
    prefix="/template",
    tags=["Users"]
)

@router.get("/list", name="users:list")
async def users_list(
    request: Request,
    session: Annotated[AsyncSession, Depends(db_helper.get_session)]
):

    users = await get_all_users(session)
    return templates.TemplateResponse(
        request=request,
        name="users/list.html",
        context={"users": users}
    )



