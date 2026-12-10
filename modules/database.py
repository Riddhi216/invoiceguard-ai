import sqlite3
from pathlib import Path

from modules.schemas import InvoiceData


DATABASE_PATH = Path(__file__).resolve().parent.parent / "invoiceguard.db"


def get_connection():
    """Create a connection to the SQLite database."""
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    """Create the invoices table if it does not exist."""
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS invoices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vendor_name TEXT,
                invoice_number TEXT,
                invoice_date TEXT,
                due_date TEXT,
                currency TEXT,
                subtotal TEXT,
                tax TEXT,
                total TEXT,
                status TEXT DEFAULT 'Pending Human Review',
                issues TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_invoice(invoice: InvoiceData, issues: list[str] | None = None):
    """Save an extracted invoice for human review."""
    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO invoices (
                vendor_name,
                invoice_number,
                invoice_date,
                due_date,
                currency,
                subtotal,
                tax,
                total,
                status,
                issues
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            invoice.vendor_name,
            invoice.invoice_number,
            str(invoice.invoice_date) if invoice.invoice_date else None,
            str(invoice.due_date) if invoice.due_date else None,
            invoice.currency,
            str(invoice.subtotal) if invoice.subtotal is not None else None,
            str(invoice.tax) if invoice.tax is not None else None,
            str(invoice.total) if invoice.total is not None else None,
            "Pending Human Review",
            "\n".join(issues or []),
        ))

        return cursor.lastrowid


def get_all_invoices():
    """Return all saved invoices, newest first."""
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT * FROM invoices
            ORDER BY created_at DESC, id DESC
        """).fetchall()

        return [dict(row) for row in rows]

def update_invoice_status(invoice_id: int, status: str):
    """Update an invoice's status after human review."""

    allowed_statuses = {
        "Pending Human Review",
        "Reviewed - No Issue",
        "Needs Follow-up",
        "Rejected by Reviewer",
    }

    if status not in allowed_statuses:
        raise ValueError("Invalid review status")

    with get_connection() as connection:
        cursor = connection.execute(
            "UPDATE invoices SET status = ? WHERE id = ?",
            (status, invoice_id)
        )

        return cursor.rowcount > 0
