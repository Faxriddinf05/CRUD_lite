from pydantic import BaseModel, EmailStr


class CreateUser(BaseModel):
    name : str
    email : EmailStr
    number : int
    is_active : bool

class UpdateUser(CreateUser):
    pass

class UserBody(BaseModel):
    id: int
    name: str
    email: EmailStr
    number: int
    is_active: bool