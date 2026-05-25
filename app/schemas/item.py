"""
Pydantic schemas for Item (Product/Service) entity.
"""

from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class ItemCreate(BaseModel):
    """Schema for creating a new item."""
    company_id: int = Field(..., description="Company ID")
    product_name: str = Field(..., min_length=2, max_length=255, description="Product/Service name")
    description: Optional[str] = Field(None, max_length=1000, description="Product description")
    price: float = Field(..., gt=0, description="Unit price")
    tax_percentage: float = Field(default=18.0, ge=0, le=100, description="Tax percentage")


class ItemUpdate(BaseModel):
    """Schema for updating item information."""
    product_name: Optional[str] = Field(None, min_length=2, max_length=255, description="Product/Service name")
    description: Optional[str] = Field(None, max_length=1000, description="Product description")
    price: Optional[float] = Field(None, gt=0, description="Unit price")
    tax_percentage: Optional[float] = Field(None, ge=0, le=100, description="Tax percentage")


class ItemResponse(BaseModel):
    """Schema for item response."""
    id: int = Field(..., description="Item ID")
    company_id: int = Field(..., description="Company ID")
    product_name: str = Field(..., description="Product/Service name")
    description: Optional[str] = Field(None, description="Product description")
    price: float = Field(..., description="Unit price")
    tax_percentage: float = Field(..., description="Tax percentage")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    
    class Config:
        from_attributes = True


class ItemListResponse(BaseModel):
    """Schema for paginated item list response."""
    total: int = Field(..., description="Total items count")
    page: int = Field(..., description="Current page")
    page_size: int = Field(..., description="Page size")
    items: list[ItemResponse] = Field(..., description="Items list")
