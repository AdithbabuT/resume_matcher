"""
Resume PDF parser service.
Extracts textual content from binary PDF resume data using pdfplumber with fallback.
"""

import io
from typing import Optional

try:
    import pdfplumber
    HAS_PDFPLUMBER = True
except ImportError:
    HAS_PDFPLUMBER = False


class ResumeParserError(Exception):
    """Exception raised when PDF parsing fails."""
    pass


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Extract readable text from a PDF resume byte stream.
    """
    if not file_bytes:
        raise ResumeParserError("Received empty PDF file buffer.")

    if not HAS_PDFPLUMBER:
        # Fallback raw byte text extraction if pdfplumber is not installed in local environment
        try:
            raw_text = file_bytes.decode("utf-8", errors="ignore")
            # Filter non-printable ASCII
            printable = "".join([c for c in raw_text if c.isprintable() or c in "\n\r\t"])
            if len(printable.strip()) >= 20:
                return printable.strip()
        except Exception:
            pass
        raise ResumeParserError("pdfplumber library is required for full PDF extraction.")

    try:
        text = ""
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

        if not text.strip():
            raise ResumeParserError("No readable text found in resume")

        return text.strip()

    except ResumeParserError:
        raise
    except Exception as e:
        raise ResumeParserError(f"Invalid or unsupported PDF file: {str(e)}")
