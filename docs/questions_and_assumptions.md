# InvoiceGuard AI – Questions, Assumptions and Limitations

## 1. Project Questions

The following questions help define how InvoiceGuard AI should process invoices:

1. Which invoice formats should the application support?
2. Which invoice fields are important for validation?
3. How should missing or unclear information be handled?
4. How can the application identify possible duplicate invoices?
5. Should invoices with validation issues be automatically approved?
6. How should a human reviewer record their decision?
7. How should invoice information be stored securely?

## 2. Assumptions

The project currently uses these assumptions:

- Invoices are provided as PDF files or common image formats such as PNG and JPG.
- Invoice information may be printed or scanned.
- Vendor name and invoice number are the primary fields used for duplicate detection.
- Invoice amounts are compared using a small rounding tolerance of 0.01.
- Some invoice fields may be missing or difficult to read.
- Gemini is used to extract structured information from invoice content.
- Tesseract OCR is used to read text from image-based invoices.
- Extracted information must be checked before it is relied upon.
- Every invoice requires human review before any real-world approval or payment decision.
- The application is a demonstration project and is not connected to a real payment system.

## 3. Limitations

- OCR may produce incorrect text when an invoice image is blurry, rotated, or poorly scanned.
- AI extraction may misunderstand invoice fields or amounts.
- Duplicate detection currently relies mainly on vendor name and invoice number. It may not detect duplicates when these details differ.
- The application does not verify whether a vendor is genuine.
- The application does not connect to banks, accounting software, or payment systems.
- SQLite is used for local data storage and is not designed as a complete multi-user production database.
- Internet access is required for Gemini-based extraction.
- Gemini API availability, usage limits, and response times may affect processing.
- The application has not been tested against every possible invoice layout or currency format.
- Human reviewers are responsible for checking extracted information and making final decisions.

## 4. Future Improvements

Possible improvements include:

- Support for additional invoice formats.
- Better handling of low-quality scanned documents.
- More advanced duplicate detection.
- Reviewer comments and a complete audit trail.
- Stronger authentication and access control.
- More comprehensive automated and real-world testing.
- Deployment using a production-ready database and secure configuration.

## 5. Safety Principle

InvoiceGuard AI is designed to assist invoice reviewers, not replace them.

It flags missing information, calculation errors, and possible duplicates. It does not automatically approve invoices or initiate payments. A human reviewer must make the final decision.
