from pydantic import BaseModel, EmailStr, ConfigDict
from enum import Enum
from typing import Optional, List
from datetime import datetime


class RoleEnum(str, Enum):
    """User role enumeration."""
    admin = "admin"
    user = "user"


# Request schemas
class UserCreate(BaseModel):
    """Schema for user creation."""
    username: str
    email: EmailStr
    password: str
    role: RoleEnum = RoleEnum.user


class CreateUserRequest(BaseModel):
    """Schema for admin user creation."""
    username: str
    email: EmailStr
    password: str
    role: RoleEnum = RoleEnum.user


class UserLogin(BaseModel):
    """Schema for user login."""
    username: str
    password: str


class UserUpdate(BaseModel):
    """Schema for user profile updates."""
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    profile_picture: Optional[str] = None


# Response schemas
class UserResponse(BaseModel):
    """Schema for user profile response."""
    id: int
    username: str
    email: str
    role: str
    profile_picture: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class UserOut(BaseModel):
    """Schema for detailed user output."""
    id: int
    username: str
    email: EmailStr
    role: str
    profile_picture: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class UsersPage(BaseModel):
    """Schema for paginated user list."""
    total: int
    page: int
    page_size: int
    items: List[UserOut]


class Token(BaseModel):
    """Schema for JWT token response."""
    access_token: str
    token_type: str