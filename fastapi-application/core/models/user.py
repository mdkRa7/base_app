from .base import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import UniqueConstraint
from .int_id_pk_mixins import IntIdPkMixin
class User(IntIdPkMixin, Base):
    username: Mapped[str] = mapped_column(unique=True)
    foo: Mapped[int]
    bar: Mapped[int]
    pin: Mapped[int]

    __table_args__ = (
        UniqueConstraint("foo", "bar", "pin"),
    )
