# InvoiceGuard AI

**AI-Powered Invoice Extraction and Validation**

InvoiceGuard AI is a beginner-friendly invoice processing application built for the SmartDocs Associate Developer – Early Careers hiring challenge.

It uses AI and OCR to extract invoice information, validate important fields and calculations, and flag possible duplicate invoices for human review.

## Features

- Upload PDF and image invoices (PNG and JPG).
- Extract text from PDFs using PyMuPDF.
- Read image-based invoices using Tesseract OCR.
- Extract structured invoice data using Google's Gemini API.
- Validate required fields, invoice dates, line totals, subtotals, and grand totals.
- Detect possible duplicate invoices using vendor name and invoice number.
- Store invoice records and review statuses in SQLite.
- Review invoices through a Streamlit interface.
- Display dashboard information and validation results.

## Technology Stack

- **Python** – application logic
- **Streamlit** – user interface
- **Google Gemini API** – AI-based invoice extraction
- **PyMuPDF** – PDF text extraction
- **Tesseract OCR and pytesseract** – image text extraction
- **Pydantic** – structured data validation
- **SQLite** – local database
- **pytest** – automated testing

## Project Structure

```text
invoiceguard-ai/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── modules/
│   ├── extractor.py
│   ├── validator.py
│   ├── duplicate_checker.py
│   ├── database.py
│   └── schemas.py
├── tests/
│   ├── test_validator.py
│   └── test_duplicates.py
└── docs/
    ├── questions_and_assumptions.md
    └── verification_log.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd invoiceguard-ai
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual repository URL.

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Tesseract OCR

Tesseract OCR must be installed separately on your system.

For Debian-based Linux systems:

```bash
sudo apt update
sudo apt install tesseract-ocr
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root and add:

```text
GOOGLE_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key. Never commit `.env` or share your API key publicly.

### 6. Run the application

```bash
streamlit run app.py
```

Open the local address displayed in the terminal, usually:

`http://localhost:8501`

## Running Tests

Run the automated test suite with:

```bash
python -m pytest -v
```

The current automated test suite contains seven tests covering invoice validation and duplicate detection.

## Documentation

- `docs/questions_and_assumptions.md` – project assumptions, questions, limitations, and future improvements.
- `docs/verification_log.md` – manual testing and automated test results.

## Safety and Human Review

InvoiceGuard AI is an assistance tool, not an autonomous payment system.

- Extracted invoice information may contain errors.
- Possible duplicates and validation issues require investigation.
- Human reviewers must check the information and make the final decision.
- The application does not automatically approve invoices or initiate payments.

## Current Project Status

The core invoice extraction, validation, duplicate detection, database, and human review features have been implemented.

The project is undergoing final testing and submission preparation. It is a demonstration project and has not been assessed as production-ready.

## Future Improvements

- Improve extraction from low-quality scanned invoices.
- Add reviewer comments and a more complete audit trail.
- Improve duplicate detection.
- Add authentication and access controls.
- Support production-ready database and deployment options.
