
from decimal import Decimal

from modules.schemas import InvoiceData


def validate_invoice(invoice: InvoiceData) -> list[str]:
    issues = []

    # Check required information
    if not invoice.vendor_name:
        issues.append("Missing vendor name")

    if not invoice.invoice_number:
        issues.append("Missing invoice number")

    if not invoice.invoice_date:
        issues.append("Missing invoice date")

    if not invoice.currency:
        issues.append("Missing currency")

    if invoice.total is None:
        issues.append("Missing invoice total")

    # Check invoice dates
    if invoice.invoice_date and invoice.due_date:
        if invoice.due_date < invoice.invoice_date:
            issues.append("Due date is earlier than invoice date")

    # Check line item calculations
    calculated_subtotal = Decimal("0")
    can_check_subtotal = True

    for item in invoice.line_items:
        if item.quantity is None or item.unit_price is None:
            can_check_subtotal = False
            continue

        calculated_line_total = item.quantity * item.unit_price

        if item.line_total is not None:
            if abs(item.line_total - calculated_line_total) > Decimal("0.01"):
                issues.append(
                    f"Incorrect line total for: {item.description}"
                )

        calculated_subtotal += calculated_line_total

    # Check subtotal
    if invoice.subtotal is not None and can_check_subtotal:
        if abs(invoice.subtotal - calculated_subtotal) > Decimal("0.01"):
            issues.append("Subtotal does not match line items")

    # Check grand total
    if invoice.subtotal is not None and invoice.tax is not None:
        expected_total = invoice.subtotal + invoice.tax

        if invoice.total is not None:
            if abs(invoice.total - expected_total) > Decimal("0.01"):
                issues.append("Grand total does not match subtotal plus tax")

    return issues
