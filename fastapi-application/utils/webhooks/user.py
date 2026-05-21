from core.schemas.user import UserRead, UserRegisteredNotification
from core.models import User
import logging
import aiohttp
import time

WEBHOOK_URL = "https://httpbin.org/post"

log = logging.getLogger(__name__)


async def send_new_user_notification(user: User):
    wb_data = UserRegisteredNotification(
        user=UserRead.model_validate(user),
        ts=int(time.time()),
    ).model_dump()
    async with aiohttp.ClientSession() as session:
        async with session.post(url=WEBHOOK_URL, json=wb_data) as response:
            data = await response.json()
            log.info("Sent webhook...response: %s", data)
