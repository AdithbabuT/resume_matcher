"""
LLM and Analysis Service for Resume and Job Description extraction.
"""

from typing import Dict, Any


class LLMResponseError(Exception):
    """Exception raised when LLM extraction or parsing fails."""
    pass


def extract_resume_info(text: str) -> Dict[str, Any]:
    """
    Extract structured candidate info and preview from extracted resume text.
    """
    if not text:
        raise LLMResponseError("Resume text cannot be empty.")
    return {
        "status": "extracted",
        "character_count": len(text),
        "preview": text[:500]
    }


def extract_jd_info(text: str) -> Dict[str, Any]:
    """
    Extract structured job requirements from validated job description.
    """
    if not text:
        raise LLMResponseError("Job description text cannot be empty.")
    return {
        "status": "validated",
        "character_count": len(text),
        "preview": text[:500]
    }
