from typing import Annotated, TYPE_CHECKING

from core.authentication.user_manager import UserManager
from fastapi import Depends, BackgroundTasks
from .users import get_user_db

if TYPE_CHECKING:
    from fastapi_users_db_sqlalchemy import SQLAlchemyUserDatabase


async def get_user_manager(
    user_db: Annotated[
        "SQLAlchemyUserDatabase",
        Depends(get_user_db),
    ]
    # bg: BackgroundTasks
):
    yield UserManager(user_db=user_db)
