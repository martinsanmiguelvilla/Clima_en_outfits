from pydantic import BaseModel, EmailStr
from typing import Optional


class UserCreate(BaseModel):
    name: str
    last_name: str
    email: EmailStr
    city: str

class UserResponse(BaseModel):
    id: int
    name: str
    last_name: str
    email: EmailStr
    city: str

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    city: Optional[str] = None