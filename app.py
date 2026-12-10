import os
import tempfile

import streamlit as st

from modules.extractor import extract_invoice_text, extract_invoice_data
from modules.validator import validate_invoice
from modules.duplicate_checker import is_duplicate
from modules.database import initialize_database, save_invoice, get_all_invoices
from modules.schemas import InvoiceData


st.set_page_config(
    page_title="InvoiceGuard AI",
    page_icon="🛡️",
    layout="wide"
)

initialize_database()

st.title("🛡️ InvoiceGuard AI")
st.subheader("AI-powered Invoice Extraction & Verification")

st.write(
    "Upload an invoice to extract its details, "
    "check calculations, and identify possible duplicates."
)

st.divider()

# Load previously saved invoices
existing_records = get_all_invoices()

total_invoices = len(existing_records)

pending_invoices = sum(
    1 for record in existing_records
    if record["status"] == "Pending Human Review"
)

duplicate_count = sum(
    1 for record in existing_records
    if "Possible duplicate invoice" in (record["issues"] or "")
)

# Dashboard
st.header("📊 Verification Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Invoices Uploaded", total_invoices)

with col2:
    st.metric("Pending Review", pending_invoices)

with col3:
    st.metric("Possible Duplicates", duplicate_count)

st.divider()

# Invoice upload
st.header("📄 Upload Your Invoice")

uploaded_file = st.file_uploader(
    "Choose a PDF or image invoice",
    type=["pdf", "png", "jpg", "jpeg"]
)

if uploaded_file is not None:

    st.success(f"File selected: {uploaded_file.name}")

    if st.button("🔍 Process Invoice", type="primary"):

        try:
            with st.spinner("Extracting invoice information..."):

                file_extension = os.path.splitext(
                    uploaded_file.name
                )[1].lower()

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=file_extension
                ) as temporary_file:

                    temporary_file.write(uploaded_file.getbuffer())
                    temporary_path = temporary_file.name

                try:
                    invoice_text = extract_invoice_text(temporary_path)

                    invoice = extract_invoice_data(invoice_text)

                finally:
                    os.remove(temporary_path)

            st.success("Invoice extraction completed!")

            # Validate invoice
            issues = validate_invoice(invoice)

            # Check for duplicates
            existing_invoices = [
                InvoiceData(
                    vendor_name=record["vendor_name"],
                    invoice_number=record["invoice_number"]
                )
                for record in existing_records
            ]

            duplicate_found = is_duplicate(
                invoice,
                existing_invoices
            )

            if duplicate_found:
                issues.append("Possible duplicate invoice")

            # Display extracted information
            st.header("📋 Extracted Invoice Details")

            st.json(invoice.model_dump(mode="json"))

            # Display verification results
            st.header("🔍 Verification Results")

            if issues:
                st.warning("Issues found. Human review is required.")

                for issue in issues:
                    st.write(f"⚠️ {issue}")

            else:
                st.success("No validation issues detected.")

            if duplicate_found:
                st.error(
                    "Possible duplicate detected! "
                    "Please check the existing invoice records."
                )

            # Save invoice
            invoice_id = save_invoice(invoice, issues)

            st.success(
                f"Invoice saved successfully. Record ID: {invoice_id}"
            )

            st.info(
                "Status: Pending Human Review. "
                "This application does not approve or pay invoices."
            )

        except Exception as error:
            st.error(
                "Invoice processing failed. "
                "Please check the file or try again later."
            )
            st.caption(f"Technical details: {error}")

# Previously saved invoices
st.divider()

st.header("📚 Saved Invoice Records")

records = get_all_invoices()

if records:
    st.dataframe(
        records,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No invoices have been saved yet.")

st.divider()

st.warning(
    "🛡️ Human review required: No invoice will be automatically "
    "approved or paid."
)

# Human Review Workflow
st.divider()

st.header("👩‍💼 Human Review Workflow")

review_records = get_all_invoices()

if review_records:
    pending_records = [
        record for record in review_records
        if record["status"] == "Pending Human Review"
    ]

    if pending_records:
        selected_record = st.selectbox(
            "Select an invoice to review",
            pending_records,
            format_func=lambda record: (
                f"ID {record['id']} - "
                f"{record['vendor_name']} - "
                f"{record['invoice_number']}"
            )
        )

        st.write("**Selected Invoice Details**")
        st.write("Vendor:", selected_record["vendor_name"])
        st.write("Invoice Number:", selected_record["invoice_number"])
        st.write("Total:", selected_record["currency"], selected_record["total"])
        st.write("Issues:", selected_record["issues"] or "No issues detected")

        review_status = st.selectbox(
            "Choose your review decision",
            [
                "Reviewed - No Issue",
                "Needs Follow-up",
                "Rejected by Reviewer",
            ]
        )

        if st.button("Save Human Review Decision"):
            from modules.database import update_invoice_status

            updated = update_invoice_status(
                selected_record["id"],
                review_status
            )

            if updated:
                st.success("Human review decision saved!")
                st.rerun()
            else:
                st.error("Could not update the invoice.")

    else:
        st.info("No invoices are currently pending human review.")

else:
    st.info("No saved invoices available for review.")
st.caption("InvoiceGuard AI | Smart Document Verification")
