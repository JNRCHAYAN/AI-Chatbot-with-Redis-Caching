
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.cache import RedisCache
from app.ai_engine import generate_ai_response
import uvicorn
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ai-chatbot")

app = FastAPI(title="AI Chatbot with Redis Caching")

# initialize cache (reads REDIS_URL env var or defaults to localhost)
cache = RedisCache()

class ChatRequest(BaseModel):
    query: str

class ChatResponse(BaseModel):
    query: str
    response: str
    cached: bool

@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    q = req.query.strip()
    if not q:
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    # Check cache
    cached_resp = cache.get(q)
    if cached_resp is not None:
        logger.info(f"Cache HIT for query: {q}")
        return ChatResponse(query=q, response=cached_resp, cached=True)
    else:
        logger.info(f"Cache MISS for query: {q}")
        # Generate (mock) AI response
        resp = generate_ai_response(q)
        # Store in cache with TTL (seconds)
        cache.set(q, resp, ttl=600)  # 10 minutes
        return ChatResponse(query=q, response=resp, cached=False)

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)
