
from pydantic import BaseModel
class UserAddSchema(BaseModel):
    username: str
    foo: int
    bar: int
    pin: int

class UserSchema(UserAddSchema):
    id: int
