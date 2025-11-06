
# AI Chatbot with Redis Caching (FastAPI)

## Overview
This is a simple AI chatbot built with FastAPI that integrates Redis caching to speed up responses and avoid redundant AI calls.

- POST /chat accepts `{ "query": "..." }`
- Checks Redis for cached responses (10-minute TTL)
- On cache miss, generates a mock AI response and stores it in Redis

## Run locally (without Docker)
Make sure you have Redis running locally (e.g., via Docker or your system package manager).

### Commands
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Example request (curl):
```bash
curl -X POST http://127.0.0.1:8000/chat -H 'Content-Type: application/json' -d '{"query": "What is AI?"}'
```

## Run with Docker Compose (recommended for first-time users)
This starts both Redis and the FastAPI app.

```bash
docker compose up --build
```

- API: http://localhost:8000
- Redis: localhost:6379

## Environment
- `REDIS_URL` (optional) — default: redis://localhost:6379/0

## Notes
- The AI generator is a mock function in `app/ai_engine.py`. Replace it with an actual LLM call if you have credentials.
- No virtual environment creation is included per your request.
