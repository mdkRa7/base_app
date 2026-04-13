from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped, declared_attr, de
from utils import camel_case_to_snake_case


class Base(DeclarativeBase):
    __attributes__ = True


    @declared_attr.directive
    def __tablename__(cls):
        return f"{camel_case_to_snake_case(cls.__name__)}s"


    id: Mapped[int] = mapped_column(primary_key=True)
