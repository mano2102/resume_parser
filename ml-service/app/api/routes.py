from fastapi import APIRouter, HTTPException
from app.api.schemas import (
    EmbedRequest,
    EmbedResponse,
    ParseRequest,
    ParseResponse,
    RankRequest,
    RankResponse,
    ScoreRequest,
    ScoreResponse,
)
from app.preprocessing.text import extract_resume_text, normalize_text
from app.embeddings.encoder import generate_embeddings
from app.ats_engine.score import compute_ats_score
from app.ranking.ranker import rank_candidates
from app.utils.qdrant_manager import upsert_resume, search_similar

router = APIRouter(tags=["ml"])


@router.post("/parse", response_model=ParseResponse)
def parse_resume(payload: ParseRequest):
    raw_text = extract_resume_text(payload.text)
    clean_text = normalize_text(raw_text)
    return ParseResponse(raw_text=raw_text, clean_text=clean_text)


@router.post("/embed", response_model=EmbedResponse)
def embed_text(payload: EmbedRequest):
    embedding = generate_embeddings(payload.text)
    return EmbedResponse(embedding=embedding)


@router.post("/score", response_model=ScoreResponse)
def score_candidate(payload: ScoreRequest):
    try:
        ats_score = compute_ats_score(payload.resume_text, payload.job_description)
        semantic_score = rank_candidates(payload.job_description, payload.resume_text)
        combined_score = round((ats_score * 0.45) + (semantic_score * 0.55), 2)
        return ScoreResponse(
            ats_score=ats_score,
            semantic_score=semantic_score,
            rank_score=combined_score,
            summary="Score generated successfully."
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.post("/index", response_model=IndexResponse)
def index_resume(payload: IndexRequest):
    vector = generate_embeddings(payload.resume_text)
    upsert_resume(payload.resume_id, payload.resume_text, payload.metadata or {}, vector)
    return IndexResponse(success=True, message="Resume indexed successfully.")


@router.post("/search", response_model=SearchResponse)
def search_candidates(payload: SearchRequest):
    hits = search_similar(payload.job_description, top_k=payload.top_k)
    return SearchResponse(results=hits)


@router.post("/rank", response_model=RankResponse)
def rank_resumes(payload: RankRequest):
    ranked = rank_candidates(payload.job_description, " ".join(payload.candidates))
    return RankResponse(rank_score=ranked)
