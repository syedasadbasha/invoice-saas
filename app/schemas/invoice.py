"""
Pydantic schemas for Invoice entity and related items.
"""

from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List


class InvoiceItemCreate(BaseModel):
    """Schema for creating invoice line items."""
    item_id: int = Field(..., description="Item ID")
    quantity: float = Field(..., gt=0, description="Quantity")
    unit_price: float = Field(..., gt=0, description="Unit price")
    tax_percentage: float = Field(default=18.0, ge=0, le=100, description="Tax percentage")


class InvoiceItemResponse(InvoiceItemCreate):
    """Schema for invoice item response."""
    id: int = Field(..., description="Invoice Item ID")
    invoice_id: int = Field(..., description="Invoice ID")
    line_total: float = Field(..., description="Line total (quantity * unit_price)")
    tax_amount: float = Field(..., description="Tax amount for this line")
    
    class Config:
        from_attributes = True


class InvoiceCreate(BaseModel):
    """Schema for creating a new invoice."""
    company_id: int = Field(..., description="Company ID")
    customer_id: int = Field(..., description="Customer ID")
    invoice_number: str = Field(..., min_length=1, max_length=50, description="Invoice number")
    invoice_date: Optional[datetime] = Field(None, description="Invoice date")
    due_date: datetime = Field(..., description="Due date")
    items: List[InvoiceItemCreate] = Field(..., min_items=1, description="Invoice items")
    notes: Optional[str] = Field(None, max_length=1000, description="Invoice notes")


class InvoiceUpdate(BaseModel):
    """Schema for updating invoice information."""
    due_date: Optional[datetime] = Field(None, description="Due date")
    notes: Optional[str] = Field(None, max_length=1000, description="Invoice notes")
    status: Optional[str] = Field(None, description="Invoice status")


class InvoiceResponse(BaseModel):
    """Schema for invoice response."""
    id: int = Field(..., description="Invoice ID")
    company_id: int = Field(..., description="Company ID")
    customer_id: int = Field(..., description="Customer ID")
    invoice_number: str = Field(..., description="Invoice number")
    invoice_date: datetime = Field(..., description="Invoice date")
    due_date: datetime = Field(..., description="Due date")
    subtotal: float = Field(..., description="Subtotal before tax")
    tax_amount: float = Field(..., description="Total tax amount")
    total: float = Field(..., description="Total invoice amount")
    status: str = Field(..., description="Invoice status")
    notes: Optional[str] = Field(None, description="Invoice notes")
    items: List[InvoiceItemResponse] = Field(..., description="Invoice items")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    
    class Config:
        from_attributes = True


class InvoiceListResponse(BaseModel):
    """Schema for paginated invoice list response."""
    total: int = Field(..., description="Total invoices count")
    page: int = Field(..., description="Current page")
    page_size: int = Field(..., description="Page size")
    items: list[InvoiceResponse] = Field(..., description="Invoices list")
