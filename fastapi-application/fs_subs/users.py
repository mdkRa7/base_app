import logging
from typing import Annotated

from faststream.nats import NatsRouter
from faststream import Depends, Path
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import User
from core.models import db_helper

# main helpers
from mailing.send_welcome import (
    get_email_for_faststream_and_nuts_there_was_a_trable_check_taskiq as send_take_user,
)

from crud.get_user_by_id import (
    get_user_id_with_transfer_session_for_faststream_and_nuts_alike as get_user_by_id,
)

log = logging.getLogger(__name__)


router = NatsRouter()


@router.subscriber("users.{user_id}.created")
async def send_welcome_email(
    user_id: Annotated[int, Path()],
    session: Annotated[AsyncSession, Depends(db_helper.get_session)],
) -> None:
    """
    Handle user registration:
        - Sends a welcome email to the user.
        - ffdfddf
    """

    print(f"Hello {user_id}")
    log.info(
        "Send welcome letter to user #id: #%d",
        user_id,
    )
    user: User = await get_user_by_id(
        user_id,
        session,
    )
    await send_take_user(user=user)
