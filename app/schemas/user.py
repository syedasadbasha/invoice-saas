"""
Pydantic schemas for User entity.
Used for request/response validation and API documentation.
"""

from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


class UserCreate(BaseModel):
    """Schema for creating a new user."""
    email: EmailStr = Field(..., description="User email address")
    username: str = Field(..., min_length=3, max_length=50, description="Username")
    full_name: str = Field(..., min_length=2, max_length=255, description="Full name")
    password: str = Field(..., min_length=6, description="Password")
    company_id: int = Field(..., description="Company ID")
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "john@example.com",
                "username": "johndoe",
                "full_name": "John Doe",
                "password": "secure_password",
                "company_id": 1
            }
        }


class UserLogin(BaseModel):
    """Schema for user login."""
    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., min_length=6, description="Password")


class UserUpdate(BaseModel):
    """Schema for updating user information."""
    full_name: Optional[str] = Field(None, min_length=2, max_length=255, description="Full name")
    username: Optional[str] = Field(None, min_length=3, max_length=50, description="Username")
    email: Optional[EmailStr] = Field(None, description="Email address")
    
    class Config:
        json_schema_extra = {
            "example": {
                "full_name": "Jane Doe",
                "username": "janedoe",
                "email": "jane@example.com"
            }
        }


class UserResponse(BaseModel):
    """Schema for user response."""
    id: int = Field(..., description="User ID")
    email: str = Field(..., description="User email")
    username: str = Field(..., description="Username")
    full_name: str = Field(..., description="Full name")
    company_id: int = Field(..., description="Company ID")
    is_active: bool = Field(..., description="User active status")
    is_superuser: bool = Field(..., description="Superuser status")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    
    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "email": "john@example.com",
                "username": "johndoe",
                "full_name": "John Doe",
                "company_id": 1,
                "is_active": True,
                "is_superuser": False,
                "created_at": "2024-01-01T00:00:00",
                "updated_at": "2024-01-01T00:00:00"
            }
        }


class UserListResponse(BaseModel):
    """Schema for paginated user list response."""
    total: int = Field(..., description="Total users count")
    page: int = Field(..., description="Current page")
    page_size: int = Field(..., description="Page size")
    items: list[UserResponse] = Field(..., description="Users list")
