"""
Pydantic schemas for Company entity.
"""

from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


class CompanyCreate(BaseModel):
    """Schema for creating a new company."""
    name: str = Field(..., min_length=2, max_length=255, description="Company name")
    email: EmailStr = Field(..., description="Company email")
    phone: Optional[str] = Field(None, max_length=20, description="Phone number")
    address: Optional[str] = Field(None, max_length=500, description="Company address")
    city: Optional[str] = Field(None, max_length=100, description="City")
    state: Optional[str] = Field(None, max_length=100, description="State/Province")
    postal_code: Optional[str] = Field(None, max_length=20, description="Postal code")
    country: Optional[str] = Field(None, max_length=100, description="Country")
    gst_number: Optional[str] = Field(None, max_length=50, description="GST/Tax number")
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Acme Corporation",
                "email": "contact@acme.com",
                "phone": "+1234567890",
                "address": "123 Main St",
                "city": "New York",
                "state": "NY",
                "postal_code": "10001",
                "country": "USA",
                "gst_number": "12345678"
            }
        }


class CompanyUpdate(BaseModel):
    """Schema for updating company information."""
    name: Optional[str] = Field(None, min_length=2, max_length=255, description="Company name")
    email: Optional[EmailStr] = Field(None, description="Company email")
    phone: Optional[str] = Field(None, max_length=20, description="Phone number")
    address: Optional[str] = Field(None, max_length=500, description="Company address")
    city: Optional[str] = Field(None, max_length=100, description="City")
    state: Optional[str] = Field(None, max_length=100, description="State/Province")
    postal_code: Optional[str] = Field(None, max_length=20, description="Postal code")
    country: Optional[str] = Field(None, max_length=100, description="Country")
    gst_number: Optional[str] = Field(None, max_length=50, description="GST/Tax number")


class CompanyResponse(BaseModel):
    """Schema for company response."""
    id: int = Field(..., description="Company ID")
    name: str = Field(..., description="Company name")
    email: str = Field(..., description="Company email")
    phone: Optional[str] = Field(None, description="Phone number")
    address: Optional[str] = Field(None, description="Company address")
    city: Optional[str] = Field(None, description="City")
    state: Optional[str] = Field(None, description="State/Province")
    postal_code: Optional[str] = Field(None, description="Postal code")
    country: Optional[str] = Field(None, description="Country")
    gst_number: Optional[str] = Field(None, description="GST/Tax number")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    
    class Config:
        from_attributes = True


class CompanyListResponse(BaseModel):
    """Schema for paginated company list response."""
    total: int = Field(..., description="Total companies count")
    page: int = Field(..., description="Current page")
    page_size: int = Field(..., description="Page size")
    items: list[CompanyResponse] = Field(..., description="Companies list")
