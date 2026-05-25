import logging
from asyncio import sleep
from .send_email import send_email
from core.models import User
from crud.get_user_by_id import get_user_id

log = logging.getLogger(__name__)

async def immitation_slow_mail(*, user_id: int):
    # иммитация медленного письма
    await sleep(5)
    user: User = await get_user_id(id=user_id)
    try:
        await send_email(
            "ggdgjdd",
            recipient=user.email,
            subject=f"My first letter to {user.email}",
        )
        log.warning("The mail was sent to user %s", user.email)
    except Exception:
        log.exception("The mail was sent to user %s", user.email)

async def get_email_for_faststream_and_nuts_there_was_a_trable_check_taskiq(*, user: User):
    try:
        await send_email(
            "ggdgjdd",
            recipient=user.email,
            subject=f"My first letter to {user.email}",
        )
        log.warning("The mail was sent to user %s", user.email)
    except Exception:
        log.exception("The mail was sent to user %s", user.email)