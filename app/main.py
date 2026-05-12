from fastapi import FastAPI

from app.graph.workflow import workflow
from app.models import AnalyzeRequest, AnalyzeResponse

app = FastAPI(title="AI Resume Analyzer")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(request: AnalyzeRequest):
    result = workflow.invoke({
        "resume_text": request.resume_text,
        "job_description": request.job_description,
    })
    return AnalyzeResponse(
        match_score=result["match_score"],
        keyword_match_accuracy=result["keyword_match_accuracy"],
        matched_keywords=result["matched_keywords"],
        missing_keywords=result["missing_keywords"],
        recommendations=result["recommendations"],
        summary=result["summary"],
    )
