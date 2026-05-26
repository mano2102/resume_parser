from typing import List, Optional
import numpy as np
from app.preprocessing.text import normalize_text
from app.embeddings.encoder import generate_embeddings


def _cosine_similarity(a: List[float], b: List[float]) -> float:
    a_arr = np.array(a, dtype=float)
    b_arr = np.array(b, dtype=float)
    dot = np.dot(a_arr, b_arr)
    norm = np.linalg.norm(a_arr) * np.linalg.norm(b_arr)
    return float(dot / norm) if norm > 0 else 0.0


def rank_candidates(job_description: str, resume_text: str) -> float:
    job = normalize_text(job_description)
    candidate = normalize_text(resume_text)

    if not job or not candidate:
        return 0.0

    similarity_score = 0.0
    try:
        job_vector = generate_embeddings(job_description)
        resume_vector = generate_embeddings(resume_text)
        similarity_score = _cosine_similarity(job_vector, resume_vector) * 100.0
    except Exception:
        similarity_score = 0.0

    token_overlap = len(set(job.split()).intersection(set(candidate.split())))
    lexical_score = min(100.0, token_overlap * 2.5)

    final_score = (similarity_score * 0.65) + (lexical_score * 0.35)
    return round(final_score, 2)
