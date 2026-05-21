from fastapi import Depends

from core.models import User
from core.models import db_helper

from core.models.db_helper import db_helper
async def get_user_id(
    id: int,
) -> User | None:
    async with db_helper.session() as session:
        return await session.get(User, id)

