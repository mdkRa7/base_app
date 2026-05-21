from fastapi import APIRouter

router = APIRouter(
    # prefix=settings
    # tags=["Webhooks"]
)
from core.schemas.user import UserRegisteredNotification


@router.post("user-created")
def notify_user_created(data: UserRegisteredNotification):
    """
    This webhook
    """
