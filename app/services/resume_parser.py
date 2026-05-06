from app.services.llm import invoke

SYSTEM_PROMPT = """You are a resume parsing assistant. Extract structured information from the resume text.
Return ONLY valid JSON with this exact schema:
{
  "skills": ["skill1", "skill2"],
  "experience": [{"title": "...", "company": "...", "duration": "...", "description": "..."}],
  "education": [{"degree": "...", "institution": "...", "year": "..."}]
}"""


def parse(resume_text: str) -> dict:
    return invoke(SYSTEM_PROMPT, resume_text)
