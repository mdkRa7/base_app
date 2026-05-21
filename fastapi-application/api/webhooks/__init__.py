from fastapi import APIRouter
from .user import router as user_router
from core.config import settings

webhooks_router = APIRouter()

webhooks_router.include_router(user_router)
