# AI Resume Analyzer

Evaluates resumes against job descriptions using Claude and LangGraph.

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

## Usage

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"resume_text": "...", "job_description": "..."}'
```

## Tests

```bash
pytest tests/
```

## Deploy to AWS

```bash
sam build
sam deploy --guided --parameter-overrides AnthropicApiKey=your-key
```
