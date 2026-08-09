<div align="center">

# 📄 Resume Matcher & Parser API

[![CI](https://github.com/AdithbabuT/resume_matcher/actions/workflows/ci.yml/badge.svg)](https://github.com/AdithbabuT/resume_matcher/actions)
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?logo=fastapi)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**An asynchronous FastAPI service that extracts text from candidate PDF resumes, validates job descriptions, and matches candidate profiles against role requirements.**

[Features](#-features) • [Architecture](#-architecture) • [Quickstart](#-quickstart) • [API Documentation](#-api-documentation) • [Testing](#-testing)

</div>

---

## 🌟 Overview

The **Resume Matcher API** provides high-throughput document parsing and semantic matching between applicant resumes (PDF format) and target Job Descriptions (JDs). Built with **FastAPI**, **pdfplumber**, and modular service extractors, it offers full Swagger OpenAPI documentation and easy containerization.

---

## ✨ Features

- **📑 PDF Resume Extraction**: Extracts text streams from multi-page PDF resumes using `pdfplumber`.
- **✅ Job Description Validation**: Enforces length and syntax validation on input job postings.
- **⚡ Asynchronous FastAPI Backend**: High-performance async request handling with automatic OpenAPI specs at `/docs`.
- **🧩 Service-Oriented Architecture**: Clean separation between routes, services (`resume_parser`, `jd_parser`, `llm_service`), and prompt utilities.
- **🛡️ Full Pytest Coverage**: Automated unit and endpoint integration tests via FastAPI's `TestClient`.

---

## 🏗️ Architecture

```
[Client (cURL / Frontend / Web)]
             │
             ▼  Multipart Form (Resume PDF + JD String)
     [FastAPI Router: /analyze]
             │
   ┌─────────┴─────────┐
   ▼                   ▼
[PDF Parser]    [JD Validator]
(pdfplumber)     (Validation)
   │                   │
   └─────────┬─────────┘
             ▼
[LLM / Matcher Analysis Service]
             │
             ▼
   [JSON Analysis Output]
```

---

## 🚀 Quickstart

### 1. Clone the Repository
```bash
git clone https://github.com/AdithbabuT/resume_matcher.git
cd resume_matcher
```

### 2. Set Up Virtual Environment
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Start Development Server
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
*Interactive Swagger UI available at: `http://localhost:8000/docs`*

---

## 🔌 API Documentation

### 1. Health Check
- **Endpoint**: `GET /health`
- **Response**:
```json
{
  "status": "ok",
  "service": "Resume Analyzer API"
}
```

### 2. Analyze Resume & Match Job Description
- **Endpoint**: `POST /analyze`
- **Content-Type**: `multipart/form-data`
- **Form Fields**:
  - `resume`: Binary PDF file upload
  - `job_description`: String containing minimum 50 characters of job text

#### Example cURL Request:
```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "resume=@/path/to/resume.pdf" \
  -F "job_description=Seeking a Machine Learning Engineer with 3+ years of experience in Python, PyTorch, Docker, and RAG architectures."
```

#### Example Response:
```json
{
  "status": "success",
  "resume": {
    "status": "extracted",
    "character_count": 1420,
    "preview": "Adith Babu - AI/ML Engineer..."
  },
  "job_description": {
    "status": "validated",
    "character_count": 115,
    "preview": "Seeking a Machine Learning Engineer..."
  }
}
```

---

## 📂 Repository Structure

```
resume_matcher/
├── .github/
│   └── workflows/
│       └── ci.yml               # GitHub Actions CI pipeline
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py            # API endpoint definitions
│   ├── services/
│   │   ├── __init__.py
│   │   ├── jd_parser.py         # JD validation & preprocessing
│   │   ├── llm_service.py       # Matching & extraction service
│   │   └── resume_parser.py     # PDF text extraction
│   ├── utils/
│   │   ├── __init__.py
│   │   └── prompt_templates.py  # Structured prompt engineering templates
│   ├── __init__.py
│   └── main.py                  # FastAPI Application entry point
├── tests/
│   ├── __init__.py
│   └── test_api.py              # Automated test suite
├── .env.example
├── .gitignore
├── LICENSE                      # MIT License
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## 🧪 Testing

Execute automated unit and integration tests:
```bash
pytest tests/ -v
```

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
