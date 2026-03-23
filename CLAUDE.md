# Life Agent

A personal AI life agent built with FastAPI, Ollama (local LLM), and Qdrant (local vector store).

## Architecture

- **Backend**: FastAPI (`backend/`)
  - `routers/chat.py` — main chat endpoint, retrieves relevant memories and calls Ollama
  - `routers/memory.py` — manual memory save/search endpoints
  - `routers/integrations.py` — Google Gmail/Calendar integration (stub, not yet implemented)
- **Memory**: `memory/store.py` — Qdrant vector store using fastembed (`BAAI/bge-small-en-v1.5`, 384-dim cosine)
- **Integrations**: `integrations/` — placeholder for Gmail/Calendar sync

## Stack

- LLM: Ollama running locally (`deepseek-r1:7b` by default)
- Vector DB: Qdrant embedded (no Docker), stored at `./data/qdrant`
- Embeddings: fastembed via `qdrant-client[fastembed]`
- Python 3.11, venv at `./venv`

## Environment (`.env`)

```
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=deepseek-r1:7b
QDRANT_PATH=./data/qdrant
GOOGLE_CLIENT_ID=        # not yet configured
GOOGLE_CLIENT_SECRET=    # not yet configured
```

## Current State

- Chat + memory (save/search) endpoints are functional
- Google integrations (Gmail, Calendar) are stubbed out — next major area to build
- No frontend yet

## Running

```bash
source venv/bin/activate
uvicorn backend.main:app --reload   # (assuming main.py exists or needs to be created)
```
