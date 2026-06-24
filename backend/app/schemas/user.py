"""User request/response schemas"""
from pydantic import BaseModel, EmailStr
from datetime import datetime
from app.models.user import UserRole

class UserCreate(BaseModel):
    """User creation schema"""
    email: EmailStr
    username: str
    full_name: str | None = None
    password: str
    role: UserRole = UserRole.CUSTOMER

class UserResponse(BaseModel):
    """User response schema"""
    id: int
    email: str
    username: str
    full_name: str | None
    role: UserRole
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
