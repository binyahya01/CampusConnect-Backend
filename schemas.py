from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr


# ==================================================
# USER SCHEMAS
# ==================================================

class UserRegister(BaseModel):
    fullname: str
    matric_number: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    fullname: str
    matric_number: str
    email: EmailStr
    profile_image: Optional[str] = None
    is_online: bool
    last_seen: datetime
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==================================================
# TOKEN SCHEMAS
# ==================================================

class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: Optional[str] = None


# ==================================================
# MESSAGE SCHEMAS
# ==================================================

class MessageCreate(BaseModel):
    receiver_id: int
    message: str


class MessageResponse(BaseModel):
    id: int
    sender_id: int
    receiver_id: int
    message: Optional[str]
    image_path: Optional[str]
    message_type: str
    is_read: bool
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)


# ==================================================
# GENERAL RESPONSE
# ==================================================

# ==================================================
# MESSAGE SCHEMAS
# ==================================================

class MessageCreate(BaseModel):
    receiver_id: int
    message: str


class MessageResponse(BaseModel):
    id: int
    sender_id: int
    receiver_id: int
    message: Optional[str]
    image_path: Optional[str]
    message_type: str
    is_read: bool
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)


# ==================================================
# GENERAL RESPONSE
# ==================================================

class SuccessResponse(BaseModel):
    message: str