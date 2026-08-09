from fastapi import APIRouter, UploadFile, File, Form, HTTPException

from app.services.resume_parser import extract_text_from_pdf, ResumeParserError
from app.services.jd_parser import validate_job_description, JDValidationError
from app.services.llm_service import extract_resume_info, extract_jd_info, LLMResponseError

router = APIRouter()


@router.get("/health")
def health():
    return {"status": "ok", "service": "Resume Analyzer API"}


@router.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):
    try:
        # 1. Read resume PDF bytes
        resume_bytes = await resume.read()

        # 2. Extract resume text
        resume_text = extract_text_from_pdf(resume_bytes)

        # 3. Validate job description
        jd_text = validate_job_description(job_description)

        # 4. Extract structured info using LLM / Analysis service
        resume_data = extract_resume_info(resume_text)
        jd_data = extract_jd_info(jd_text)

        return {
            "status": "success",
            "resume": resume_data,
            "job_description": jd_data
        }

    except ResumeParserError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except JDValidationError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except LLMResponseError as e:
        raise HTTPException(status_code=500, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")
