# Intelligent BOQ Pricing & Estimation System

> Automates the full lifecycle of construction tender Bill of Quantities (BOQ) processing — from raw email attachments to final commercial reports — with zero manual intervention.

---

## 🎯 What it does

Construction companies receive BOQ files daily via email in inconsistent formats (PDF tables, messy Excel sheets). This system ingests them, normalizes the data using AI, prices every line item, and returns a ready-to-send commercial BOQ — automatically.

**Before:** 4–6 hours of manual copy-paste, pricing lookup, and report formatting per BOQ  
**After:** 4-5 minutes, fully automated, runs in the background

---

## 🔄 How it works

```
Email Inbox
    ↓
Attachment Extraction (PDF / Excel)
    ↓
Data Parsing & Normalization → Structured JSON
    ↓
Gemini API — Item description normalization + schema mapping
    ↓
Pricing Engine — Historical DB lookup → Web/market fallback
    ↓
Business Rules — Cost calculation, margin application
    ↓
Report Generation — Final BOQ + Summary report
    ↓
Email Delivery + Archival Storage
```

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Email ingestion | IMAP / SMTP (Python) |
| PDF parsing | pdfplumber / PyMuPDF |
| Excel parsing | openpyxl / pandas |
| AI normalization | Google Gemini API |
| Backend API | FastAPI |
| Data format | JSON (strict schema) |
| Report output | Excel (.xlsx) |

---

## ✨ Key Features

- **Multi-format ingestion** — handles both PDF and Excel BOQ files from email attachments
- **AI-powered normalization** — Gemini API maps inconsistent item descriptions to a standard schema
- **Fallback pricing** — if historical DB has no match, triggers live market source lookup
- **Automated reporting** — generates final commercial BOQ + summary report
- **End-to-end delivery** — routes completed output back via email with archival copy

---

## 📁 Project Structure

```
intelligent-boq-estimation-system/
├── ingestion/
│   ├── email_fetcher.py       # IMAP email monitoring + attachment download
│   └── attachment_router.py   # Routes PDF vs Excel to correct parser
├── parsers/
│   ├── pdf_parser.py          # Extracts tabular data from PDF BOQs
│   └── excel_parser.py        # Normalizes Excel BOQ formats
├── ai/
│   └── gemini_normalizer.py   # Gemini API calls for item description mapping
├── pricing/
│   ├── db_lookup.py           # Historical pricing database queries
│   └── market_lookup.py       # Fallback web/market price fetching
├── reporting/
│   ├── boq_generator.py       # Builds final commercial BOQ Excel file
│   └── email_dispatcher.py    # SMTP delivery + archival
├── api/
│   └── main.py                # FastAPI endpoints
├── requirements.txt           # Python dependencies
├── .env.example               # Environment configuration template
└── README.md
```

---

## 🚀 Setup

```bash
git clone https://github.com/Slg-Vansh/intelligent-boq-estimation-system
cd intelligent-boq-estimation-system
pip install -r requirements.txt

# Add your credentials
cp .env.example .env
# Fill in: GEMINI_API_KEY, IMAP_HOST, IMAP_USER, IMAP_PASS, SMTP settings
```

```bash
# Run the system
uvicorn api.main:app --reload
```

---

## 📸 Screenshots

> *(Add screenshots of: raw BOQ input → parsed JSON → final Excel output)*

---

## 📬 Contact

Built by [Vansh](https://github.com/Slg-Vansh) · [LinkedIn](https://linkedin.com/in/YOUR-HANDLE) · vanshjangid1805@gmail.com
