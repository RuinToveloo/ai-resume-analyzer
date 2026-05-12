import json

from app.graph.state import AnalysisState
from app.services.llm import invoke
from app.services.resume_parser import parse


def parse_resume(state: AnalysisState) -> dict:
    parsed = parse(state["resume_text"])
    return {"parsed_resume": parsed}


def align_keywords(state: AnalysisState) -> dict:
    system = """You are a resume-to-job-description alignment assistant.
Compare the parsed resume data against the job description.
Return ONLY valid JSON with this exact schema:
{
  "match_score": 0.0 to 1.0,
  "matched_keywords": ["keyword1", "keyword2"],
  "missing_keywords": ["keyword1", "keyword2"]
}"""

    user = json.dumps({
        "parsed_resume": state["parsed_resume"],
        "job_description": state["job_description"],
    })

    result = invoke(system, user)
    matched = result["matched_keywords"]
    missing = result["missing_keywords"]
    total = len(matched) + len(missing)
    accuracy = round(len(matched) / total * 100, 1) if total > 0 else 0.0
    return {
        "match_score": result["match_score"],
        "keyword_match_accuracy": accuracy,
        "matched_keywords": matched,
        "missing_keywords": missing,
    }


def generate_recommendations(state: AnalysisState) -> dict:
    system = """You are a career advisor. Given resume analysis results, produce actionable recommendations.
Return ONLY valid JSON with this exact schema:
{
  "recommendations": ["recommendation1", "recommendation2"],
  "summary": "A brief overall assessment."
}"""

    user = json.dumps({
        "match_score": state["match_score"],
        "matched_keywords": state["matched_keywords"],
        "missing_keywords": state["missing_keywords"],
        "parsed_resume": state["parsed_resume"],
        "job_description": state["job_description"],
    })

    result = invoke(system, user)
    return {
        "recommendations": result["recommendations"],
        "summary": result["summary"],
    }
