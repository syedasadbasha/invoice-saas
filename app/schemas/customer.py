"""
Pydantic schemas for Customer entity.
"""

from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


class CustomerCreate(BaseModel):
    """Schema for creating a new customer."""
    company_id: int = Field(..., description="Company ID")
    name: str = Field(..., min_length=2, max_length=255, description="Customer name")
    email: EmailStr = Field(..., description="Customer email")
    phone: Optional[str] = Field(None, max_length=20, description="Phone number")
    address: Optional[str] = Field(None, max_length=500, description="Customer address")
    city: Optional[str] = Field(None, max_length=100, description="City")
    state: Optional[str] = Field(None, max_length=100, description="State/Province")
    postal_code: Optional[str] = Field(None, max_length=20, description="Postal code")
    gst_number: Optional[str] = Field(None, max_length=50, description="GST number")


class CustomerUpdate(BaseModel):
    """Schema for updating customer information."""
    name: Optional[str] = Field(None, min_length=2, max_length=255, description="Customer name")
    email: Optional[EmailStr] = Field(None, description="Customer email")
    phone: Optional[str] = Field(None, max_length=20, description="Phone number")
    address: Optional[str] = Field(None, max_length=500, description="Customer address")
    city: Optional[str] = Field(None, max_length=100, description="City")
    state: Optional[str] = Field(None, max_length=100, description="State/Province")
    postal_code: Optional[str] = Field(None, max_length=20, description="Postal code")
    gst_number: Optional[str] = Field(None, max_length=50, description="GST number")


class CustomerResponse(BaseModel):
    """Schema for customer response."""
    id: int = Field(..., description="Customer ID")
    company_id: int = Field(..., description="Company ID")
    name: str = Field(..., description="Customer name")
    email: str = Field(..., description="Customer email")
    phone: Optional[str] = Field(None, description="Phone number")
    address: Optional[str] = Field(None, description="Customer address")
    city: Optional[str] = Field(None, description="City")
    state: Optional[str] = Field(None, description="State/Province")
    postal_code: Optional[str] = Field(None, description="Postal code")
    gst_number: Optional[str] = Field(None, description="GST number")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    
    class Config:
        from_attributes = True


class CustomerListResponse(BaseModel):
    """Schema for paginated customer list response."""
    total: int = Field(..., description="Total customers count")
    page: int = Field(..., description="Current page")
    page_size: int = Field(..., description="Page size")
    items: list[CustomerResponse] = Field(..., description="Customers list")
