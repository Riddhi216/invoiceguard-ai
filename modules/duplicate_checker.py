from modules.schemas import InvoiceData


def normalize_text(value: str | None) -> str:
    """Normalize text for reliable comparison."""
    if not value:
        return ""

    return " ".join(value.lower().strip().split())


def is_duplicate(
    new_invoice: InvoiceData,
    existing_invoices: list[InvoiceData],
) -> bool:
    """Check whether an invoice may already exist."""

    new_number = normalize_text(new_invoice.invoice_number)
    new_vendor = normalize_text(new_invoice.vendor_name)

    # Without both values, we cannot safely confirm a match.
    if not new_number or not new_vendor:
        return False

    for existing in existing_invoices:
        existing_number = normalize_text(existing.invoice_number)
        existing_vendor = normalize_text(existing.vendor_name)

        if (
            new_number == existing_number
            and new_vendor == existing_vendor
        ):
            return True

    return False
