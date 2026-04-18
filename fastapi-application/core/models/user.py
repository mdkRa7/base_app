
from fastapi_users.db import (
    SQLAlchemyBaseUserTable,
)



from .base import Base
from .int_id_pk_mixins import IntIdPkMixin


class User(Base, IntIdPkMixin, SQLAlchemyBaseUserTable[int]):
    pass

