from fastapi import APIRouter
from pydantic import BaseModel
import ollama
import os

from memory.store import search_memories, save_memory

router = APIRouter()


class ChatRequest(BaseModel):
    message: str
    use_memory: bool = True


class ChatResponse(BaseModel):
    response: str
    memories_used: list[str] = []


@router.post("/", response_model=ChatResponse)
async def chat(req: ChatRequest):
    model = os.getenv("OLLAMA_MODEL", "deepseek-r1:7b")
    memories_used = []
    context = ""

    if req.use_memory:
        results = search_memories(req.message, limit=5)
        if results:
            memories_used = [r.payload.get("text", "") for r in results]
            context = "Relevant memories:\n" + "\n".join(f"- {m}" for m in memories_used) + "\n\n"

    prompt = f"{context}User: {req.message}"

    response = ollama.chat(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a personal life agent. You have access to the user's notes, "
                    "emails, calendar, and personal memories. Be concise, helpful, and personal."
                ),
            },
            {"role": "user", "content": prompt},
        ],
    )

    reply = response["message"]["content"]

    # Save this interaction to memory
    save_memory(
        text=f"User asked: {req.message}",
        metadata={"source": "chat", "type": "interaction"},
    )

    return ChatResponse(response=reply, memories_used=memories_used)
