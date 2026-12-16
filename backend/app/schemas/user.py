from datetime import datetime

from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)


class UserOut(BaseModel):
    id: str
    name: str
    email: EmailStr
    role: str = "customer"
    created_at: datetime

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"