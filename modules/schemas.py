
from datetime import date
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, Field


class InvoiceLineItem(BaseModel):
    description: str = "Not provided"
    quantity: Optional[Decimal] = None
    unit_price: Optional[Decimal] = None
    line_total: Optional[Decimal] = None


class InvoiceData(BaseModel):
    vendor_name: Optional[str] = None
    invoice_number: Optional[str] = None

    invoice_date: Optional[date] = None
    due_date: Optional[date] = None

    currency: Optional[str] = None

    line_items: list[InvoiceLineItem] = Field(default_factory=list)

    subtotal: Optional[Decimal] = None
    tax: Optional[Decimal] = None
    total: Optional[Decimal] = None
