from typing import Annotated

from core import broker
from core.models import User
from mailing.send_welcome import immitation_slow_mail
from core.models import db_helper
from taskiq import TaskiqDepends
from sqlalchemy.ext.asyncio import AsyncSession


# @broker.task
# async def send_welcome_email(
#     user_id: int,
#     session: Annotated[
#         AsyncSession,
#         TaskiqDepends(db_helper.get_session),
#     ],
# ):
#     user: User = await session.get(User, user_id)
#     await immitation_slow_mail(user_id=user_id)



async def send_welcome_email(
    user_id: int,
    session: Annotated[
        AsyncSession,
        TaskiqDepends(db_helper.get_session),
    ],
):
    user: User = await session.get(User, user_id)
    await immitation_slow_mail(user_id=user_id)
