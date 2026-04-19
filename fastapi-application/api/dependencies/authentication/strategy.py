from core.config import settings
from typing import TYPE_CHECKING, Annotated
from fastapi import Depends
from fastapi_users.authentication.strategy.db import (
    DatabaseStrategy,
)
from .access_tokens import get_access_tokens_db

if TYPE_CHECKING:
    from core.models import AccessToken
    from fastapi_users_db_sqlalchemy.access_token import (
        SQLAlchemyAccessTokenDatabase,
    )

def get_database_strategy(
        access_token_db: Annotated["SQLAlchemyAccessTokenDatabase[AccessToken]", Depends(get_access_tokens_db)]
):
    return DatabaseStrategy(
        database=access_token_db,
        lifetime_seconds=settings.access_token.lifetime_seconds,
    )