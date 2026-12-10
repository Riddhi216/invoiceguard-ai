
from datetime import date
from decimal import Decimal

from modules.schemas import InvoiceData, InvoiceLineItem
from modules.validator import validate_invoice


def test_valid_invoice_has_no_issues():
    invoice = InvoiceData(
        vendor_name="ABC Supplies",
        invoice_number="INV-001",
        invoice_date=date(2026, 12, 1),
        due_date=date(2026, 12, 15),
        currency="INR",
        line_items=[
            InvoiceLineItem(
                description="Office chairs",
                quantity=Decimal("2"),
                unit_price=Decimal("500"),
                line_total=Decimal("1000"),
            )
        ],
        subtotal=Decimal("1000"),
        tax=Decimal("180"),
        total=Decimal("1180"),
    )

    assert validate_invoice(invoice) == []


def test_missing_invoice_number_is_flagged():
    invoice = InvoiceData(
        vendor_name="ABC Supplies",
        invoice_date=date(2026, 12, 1),
        currency="INR",
        total=Decimal("1000"),
    )

    issues = validate_invoice(invoice)

    assert "Missing invoice number" in issues

def test_missing_required_fields_are_flagged():
    invoice = InvoiceData()

    issues = validate_invoice(invoice)

    assert "Missing vendor name" in issues
    assert "Missing invoice number" in issues
    assert "Missing invoice date" in issues
    assert "Missing currency" in issues
    assert "Missing invoice total" in issues


def test_incorrect_grand_total_is_flagged():
    invoice = InvoiceData(
        vendor_name="ABC Supplies",
        invoice_number="INV-003",
        currency="INR",
        subtotal=Decimal("1000"),
        tax=Decimal("180"),
        total=Decimal("1200"),
    )

    issues = validate_invoice(invoice)

    assert "Grand total does not match subtotal plus tax" in issues
