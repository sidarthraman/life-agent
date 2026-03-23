from fastapi import APIRouter
from pydantic import BaseModel

from memory.store import save_memory, search_memories

router = APIRouter()


class MemoryRequest(BaseModel):
    text: str
    metadata: dict = {}


class SearchRequest(BaseModel):
    query: str
    limit: int = 5


@router.post("/save")
def save(req: MemoryRequest):
    save_memory(req.text, req.metadata)
    return {"status": "saved"}


@router.post("/search")
def search(req: SearchRequest):
    results = search_memories(req.query, req.limit)
    return {
        "results": [
            {"text": r.payload.get("text"), "metadata": r.payload, "score": r.score}
            for r in results
        ]
    }
