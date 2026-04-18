
from fastapi_users.db import (
    SQLAlchemyBaseUserTable,
)

from .base import Base
from .int_id_pk_mixins import IntIdPkMixin
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import AsyncSession

class User(Base, IntIdPkMixin, SQLAlchemyBaseUserTable[int]):

    @classmethod
    def get_db(cls, session: "AsyncSession"):
        return SQLAlchemyBaseUserTable(session, User)