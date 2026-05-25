from fastapi import Request, BackgroundTasks
from fastapi_users import (
    BaseUserManager,
    IntegerIDMixin,
)
from core.models import User
from core.types.user_id import UserIdType
from core.config import settings
import logging
from utils.webhooks.user import send_new_user_notification
from core.fs_broker import broker, user_registered_publisher


log = logging.getLogger(__name__)


class UserManager(IntegerIDMixin, BaseUserManager[User, UserIdType]):
    reset_password_token_secret = settings.access_token.reset_password_token_secret
    verification_token_secret = settings.access_token.verification_token_secret

    # def __init__(self, user_db: User, background_task: BackgroundTasks):
    #     super().__init__(user_db)
    #     self.background_tasks = background_task

    async def on_after_register(
        self,
        user: User,
        request: Request | None = None,
    ):
        log.warning(
            "User %r has registered.",
            user.id,
        )

        # await send_new_user_notification(user)
        # self.background_tasks.add_task(immitation_slow_mail, user_id=user.id)
        # await send_welcome_email.kiq(user.id)
        # await broker.publish(
        #     subject="user-registered",
        #     message=user.email,
        # )
        await user_registered_publisher.publish(
            subject=f"users.{user.id}.created",
            message=None,
        )


    async def on_after_request_verify(
        self,
        user: User,
        token: str,
        request: Request | None = None,
    ):
        log.warning(
            "Verification requested for user %r. Verification token: %r",
            user.id,
            token,
        )

    async def on_after_forgot_password(
        self,
        user: User,
        token: str,
        request: Request | None = None,
    ):
        log.warning(
            "User %r has forgot their password. Reset token: %r",
            user.id,
            token,
        )
