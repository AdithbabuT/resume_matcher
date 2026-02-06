import pdfplumber
import io


class ResumeParserError(Exception):
    pass


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Extract readable text from a PDF resume.
    """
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

    except Exception:
        raise ResumeParserError("Invalid or unsupported PDF file")
