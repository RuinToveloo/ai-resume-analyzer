from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


MOCK_WORKFLOW_RESULT = {
    "resume_text": "...",
    "job_description": "...",
    "parsed_resume": {},
    "match_score": 0.75,
    "keyword_match_accuracy": 66.7,
    "matched_keywords": ["python", "fastapi"],
    "missing_keywords": ["kubernetes"],
    "recommendations": ["Add Kubernetes experience to your resume."],
    "summary": "Good match with some gaps in DevOps skills.",
}


@patch("app.main.workflow")
def test_analyze(mock_workflow):
    mock_workflow.invoke.return_value = MOCK_WORKFLOW_RESULT

    response = client.post("/analyze", json={
        "resume_text": "Experienced Python developer...",
        "job_description": "Looking for a Python developer with Kubernetes...",
    })

    assert response.status_code == 200
    data = response.json()
    assert data["match_score"] == 0.75
    assert data["keyword_match_accuracy"] == 66.7
    assert "python" in data["matched_keywords"]
    assert "kubernetes" in data["missing_keywords"]
    assert len(data["recommendations"]) > 0
    assert data["summary"] != ""


def test_analyze_validation_error():
    response = client.post("/analyze", json={"resume_text": "test"})
    assert response.status_code == 422
