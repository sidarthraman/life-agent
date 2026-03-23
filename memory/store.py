import os
import uuid
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from fastembed import TextEmbedding

COLLECTION = "life_memories"
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"
VECTOR_SIZE = 384

_client: QdrantClient = None
_embedder: TextEmbedding = None


def init_vector_store():
    global _client, _embedder
    path = os.getenv("QDRANT_PATH", "./data/qdrant")
    _client = QdrantClient(path=path)
    _embedder = TextEmbedding(model_name=EMBEDDING_MODEL)

    existing = [c.name for c in _client.get_collections().collections]
    if COLLECTION not in existing:
        _client.create_collection(
            collection_name=COLLECTION,
            vectors_config=VectorParams(size=VECTOR_SIZE, distance=Distance.COSINE),
        )


def _embed(text: str) -> list[float]:
    return list(_embedder.embed([text]))[0].tolist()


def save_memory(text: str, metadata: dict = {}):
    vector = _embed(text)
    payload = {"text": text, **metadata}
    _client.upsert(
        collection_name=COLLECTION,
        points=[PointStruct(id=str(uuid.uuid4()), vector=vector, payload=payload)],
    )


def search_memories(query: str, limit: int = 5):
    vector = _embed(query)
    results = _client.search(
        collection_name=COLLECTION,
        query_vector=vector,
        limit=limit,
        score_threshold=0.4,
    )
    return results
