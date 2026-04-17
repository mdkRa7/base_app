from sqlalchemy import select
from core.models.user import User
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Sequence
from core.schemas.user import UserAddSchema


async def get_all_users(
        session: AsyncSession,
) -> Sequence[User]:
    query = select(User).order_by(User.id)
    result = await session.scalars(query)
    return result.all()


async def create_user(
        user_data: UserAddSchema,
        session: AsyncSession,
) -> User:
    user = User(**user_data.model_dump())
    session.add(user)
    await session.commit()
    return user
