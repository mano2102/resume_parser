# ML Service

This service implements the AI backend for resume parsing, embedding generation, ATS scoring, and candidate ranking.

## Run locally

```bash
cd ml-service
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```

## API Endpoints

- `GET /health` — service health check
- `POST /ml/parse` — parse resume text
- `POST /ml/embed` — generate embeddings
- `POST /ml/score` — compute ATS and ranking scores
- `POST /ml/rank` — rank candidate resumes

## Directory structure

- `app/api/` — endpoint definitions and request schemas
- `app/preprocessing/` — text normalization and skill extraction
- `app/embeddings/` — embedding helper
- `app/ats_engine/` — ATS scoring logic
- `app/ranking/` — ranking helper
- `app/utils/` — shared configuration
