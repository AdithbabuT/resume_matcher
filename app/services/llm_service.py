def extract_resume_info(text: str):
    return {
        "message": "Resume received successfully",
        "preview": text[:500]
    }


def extract_jd_info(text: str):
    return {
        "message": "Job description received successfully",
        "preview": text[:500]
    }
