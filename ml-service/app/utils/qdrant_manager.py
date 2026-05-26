import logging
from typing import Dict, List, Optional

from qdrant_client import QdrantClient
from qdrant_client.http import models as rest

from app.utils.config import Settings
from app.embeddings.encoder import generate_embeddings

settings = Settings()
COLLECTION_NAME = "hiresense_resumes"
_VECTOR_SIZE = 384

_client: Optional[QdrantClient] = None


def get_client() -> Optional[QdrantClient]:
    global _client
    if _client is not None:
        return _client

    try:
        _client = QdrantClient(host=settings.qdrant_host, port=settings.qdrant_port, prefer_grpc=False)
    except Exception as exc:
        logging.warning("Qdrant client initialization failed: %s", exc)
        _client = None

    return _client


def ensure_collection() -> None:
    client = get_client()
    if client is None:
        return

    try:
        if not client.has_collection(collection_name=COLLECTION_NAME):
            client.recreate_collection(
                collection_name=COLLECTION_NAME,
                vectors=rest.VectorParams(size=_VECTOR_SIZE, distance=rest.Distance.COSINE),
            )
    except Exception as exc:
        logging.warning("Unable to ensure Qdrant collection: %s", exc)


def upsert_resume(resume_id: str, resume_text: str, metadata: Dict[str, str], vector: List[float]) -> None:
    client = get_client()
    if client is None:
        logging.warning("Skipping resume indexing because Qdrant is unavailable.")
        return

    ensure_collection()
    try:
        payload = {"text": resume_text, "metadata": metadata}
        point = rest.PointStruct(id=resume_id, vector=vector, payload=payload)
        client.upsert(collection_name=COLLECTION_NAME, points=[point])
    except Exception as exc:
        logging.warning("Failed to upsert resume into Qdrant: %s", exc)


def search_similar(job_description: str, top_k: int = 5) -> List[Dict[str, Optional[object]]]:
    client = get_client()
    if client is None:
        return []

    ensure_collection()
    try:
        vector = generate_embeddings(job_description)
        results = client.search(collection_name=COLLECTION_NAME, query_vector=vector, limit=top_k)
        return [
            {
                "resume_id": str(hit.id),
                "score": float(hit.score or 0.0),
                "metadata": hit.payload.get("metadata") if hit.payload else {},
                "text": hit.payload.get("text") if hit.payload else None,
            }
            for hit in results
        ]
    except Exception as exc:
        logging.warning("Qdrant search failed: %s", exc)
        return []
