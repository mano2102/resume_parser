from typing import List, Optional
import numpy as np

_MODEL = None


def _load_model() -> Optional[object]:
    global _MODEL
    if _MODEL is not None:
        return _MODEL

    try:
        from sentence_transformers import SentenceTransformer
        _MODEL = SentenceTransformer("all-MiniLM-L6-v2")
    except Exception:
        _MODEL = None

    return _MODEL


def generate_embeddings(text: str) -> List[float]:
    model = _load_model()
    if model is not None:
        vector = model.encode(text, normalize_embeddings=True)
        return vector.tolist()

    fallback = np.random.RandomState(abs(hash(text)) % (2**32)).randn(384).astype(float)
    return fallback.tolist()
