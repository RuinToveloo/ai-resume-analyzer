# AI Resume Analyzer

A Python-based generative AI service that evaluates resumes against job descriptions using LLM-based analysis. Built as a REST API deployed on AWS Lambda with API Gateway, orchestrating multi-step AI workflows with LangGraph for resume parsing, keyword alignment, and scoring.

## Features

- **LLM-powered analysis** using Claude for resume parsing, keyword alignment, and recommendation generation
- **Multi-step LangGraph workflow** with three specialized nodes: parsing, alignment, and recommendations
- **Keyword match accuracy** calculation for structured, quantitative insights
- **Serverless deployment** on AWS Lambda with API Gateway for scalable, cloud-based request handling
- **Concurrent request support** validated with 50+ simultaneous requests via async load testing

## Architecture

```
POST /analyze
    │
    ▼
┌──────────────┐     ┌──────────────────┐     ┌─────────────────────────┐
│ parse_resume │ ──▶ │ align_keywords   │ ──▶ │ generate_recommendations│
│ (Claude LLM) │     │ (Claude LLM)     │     │ (Claude LLM)            │
└──────────────┘     └──────────────────┘     └─────────────────────────┘
    Extract skills,       Match against JD,        Produce actionable
    experience, edu       compute accuracy         recommendations
```

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your ANTHROPIC_API_KEY
```

## Run locally

```bash
uvicorn app.main:app --reload
```

## API Usage

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "resume_text": "Experienced Python developer with FastAPI and AWS skills...",
    "job_description": "Looking for a Python developer with cloud experience..."
  }'
```

### Response

```json
{
  "match_score": 0.85,
  "keyword_match_accuracy": 85.0,
  "matched_keywords": ["python", "fastapi", "aws"],
  "missing_keywords": ["kubernetes"],
  "recommendations": ["Consider adding Kubernetes experience."],
  "summary": "Strong match with minor gaps in container orchestration."
}
```

## Tests

```bash
pytest tests/
```

## Load Testing

Validate concurrent request handling with the included load test script:

```bash
python scripts/load_test.py --url http://localhost:8000 --concurrency 50
```

## Deploy to AWS

```bash
sam build
sam deploy --guided --parameter-overrides AnthropicApiKey=your-key
```

## Tech Stack

- **Language**: Python 3.12
- **Framework**: FastAPI
- **AI/LLM**: Anthropic Claude (via `anthropic` SDK)
- **Workflow**: LangGraph (multi-step AI orchestration)
- **Deployment**: AWS Lambda + API Gateway (via SAM)
- **Testing**: pytest, httpx, async load testing
