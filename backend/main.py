from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from contextlib import asynccontextmanager
import os

from backend.routers import chat, memory, integrations
from memory.store import init_vector_store


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_vector_store()
    yield


app = FastAPI(title="Life Agent", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router, prefix="/chat", tags=["chat"])
app.include_router(memory.router, prefix="/memory", tags=["memory"])
app.include_router(integrations.router, prefix="/integrations", tags=["integrations"])


app.mount("/ui", StaticFiles(directory=os.path.join(os.path.dirname(__file__), "../mobile")), name="ui")


@app.get("/")
def index():
    return FileResponse(os.path.join(os.path.dirname(__file__), "../mobile/index.html"))


@app.get("/health")
def health():
    return {"status": "ok"}
