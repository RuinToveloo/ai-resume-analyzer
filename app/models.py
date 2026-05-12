from pydantic import BaseModel


class AnalyzeRequest(BaseModel):
    resume_text: str
    job_description: str


class AnalyzeResponse(BaseModel):
    match_score: float
    keyword_match_accuracy: float
    matched_keywords: list[str]
    missing_keywords: list[str]
    recommendations: list[str]
    summary: str
