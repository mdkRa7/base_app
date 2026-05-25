from fastapi import Depends

from core.models import User
from core.models import db_helper
from sqlalchemy.ext.asyncio import AsyncSession
from core.models.db_helper import db_helper
async def get_user_id(
    id: int,
) -> User | None:
    async with db_helper.session() as session:
        return await session.get(User, id)

async def get_user_id_with_transfer_session_for_faststream_and_nuts_alike(
    id: int,
    session: AsyncSession,
) -> User | None:
    return await session.get(User, id)
