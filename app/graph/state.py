from typing import Any

from typing_extensions import TypedDict


class AnalysisState(TypedDict, total=False):
    resume_text: str
    job_description: str
    parsed_resume: dict[str, Any]
    match_score: float
    keyword_match_accuracy: float
    matched_keywords: list[str]
    missing_keywords: list[str]
    recommendations: list[str]
    summary: str
