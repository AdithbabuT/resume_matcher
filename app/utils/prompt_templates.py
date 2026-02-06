RESUME_EXTRACTION_PROMPT = """
Extract the following information from the resume text.
Return ONLY valid JSON. No explanation.

JSON format:
{
  "name": "",
  "total_experience_years": 0,
  "skills": [],
  "education": [],
  "projects": []
}

Resume Text:
{resume_text}
"""


JD_EXTRACTION_PROMPT = """
Analyze the job description and extract required details.
Return ONLY valid JSON. No explanation.

JSON format:
{
  "required_skills": [],
  "min_experience": 0,
  "nice_to_have_skills": []
}

Job Description:
{jd_text}
"""
