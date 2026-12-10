from modules.schemas import InvoiceData
from modules.duplicate_checker import is_duplicate


def test_detects_exact_duplicate():
    new_invoice = InvoiceData(
        vendor_name="Bright Office Supplies",
        invoice_number="INV-001",
    )

    existing_invoice = InvoiceData(
        vendor_name="Bright Office Supplies",
        invoice_number="INV-001",
    )

    assert is_duplicate(new_invoice, [existing_invoice]) is True


def test_detects_duplicate_with_different_spacing_and_case():
    new_invoice = InvoiceData(
        vendor_name="BRIGHT OFFICE SUPPLIES",
        invoice_number="inv-001",
    )

    existing_invoice = InvoiceData(
        vendor_name="Bright Office Supplies",
        invoice_number="INV-001",
    )

    assert is_duplicate(new_invoice, [existing_invoice]) is True


def test_does_not_flag_different_invoice():
    new_invoice = InvoiceData(
        vendor_name="Bright Office Supplies",
        invoice_number="INV-002",
    )

    existing_invoice = InvoiceData(
        vendor_name="Bright Office Supplies",
        invoice_number="INV-001",
    )

    assert is_duplicate(new_invoice, [existing_invoice]) is False
