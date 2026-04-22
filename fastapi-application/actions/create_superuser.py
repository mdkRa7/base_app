import asyncio
from os import getenv

from api.dependencies.authentication.user_manager import get_user_manager, get_user_db
import contextlib

from core.authentication.user_manager import UserManager
from core.models import db_helper
from core.schemas.user import UserCreate

get_user_db_context = contextlib.asynccontextmanager(get_user_db)
get_user_manager_context = contextlib.asynccontextmanager(get_user_manager)

def_email = getenv("DEF_EMAIL", "ggg@gmail.com")
def_password = getenv("DEF_PASSWORD", "123")
def_is_active = True
def_is_superuser = True
def_is_verified = True


async def create_superuser(
    user_manager: UserManager,
    user_schema: UserCreate,
):
    super_user = await user_manager.create(
        safe=False,
        user_create=user_schema,
    )
    return super_user


async def preparation_for_superuser(
    email: str = def_email,
    password: str = def_password,
    is_active: bool = def_is_active,
    is_superuser: bool = def_is_superuser,
    is_verified: bool = def_is_verified,
):
    schema = UserCreate(
        email=email,
        password=password,
        is_active=is_active,
        is_superuser=is_superuser,
        is_verified=is_verified,
    )
    async with db_helper.session() as sa:
        async with get_user_db_context(sa) as db_user:
            async with get_user_manager_context(db_user) as db_manager:
                return await create_superuser(
                    user_manager=db_manager,
                    user_schema=schema,
                )


if __name__ == "__main__":
    asyncio.run(preparation_for_superuser())
