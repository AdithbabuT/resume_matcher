class JDValidationError(Exception):
    pass


def validate_job_description(jd_text: str) -> str:
    """
    Validate job description text.
    """
    if not jd_text or len(jd_text.strip()) < 50:
        raise JDValidationError("Job description is too short")

    return jd_text.strip()
