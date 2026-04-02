from pydantic import BaseModel, EmailStr
from typing import Optional, Literal


class UserCreate(BaseModel):
    name: str
    last_name: str
    city: str
    email: EmailStr
    phone_number: str
    whatsapp_opt_in: bool = False
    preferred_channel: Literal ["mail", "whatsapp", "both"]

class UserResponse(BaseModel):
    id: int
    name: str
    last_name: str
    city: str
    email: EmailStr
    phone_number: str
    whatsapp_opt_in: bool
    preferred_channel: str

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    city: Optional[str] = None
    phone_number: Optional[str] = None
    whatsapp_opt_in: Optional[bool] = None
    preferred_channel: Optional[str] = None 

