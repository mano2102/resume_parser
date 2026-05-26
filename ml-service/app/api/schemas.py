from pydantic import BaseModel
from typing import List, Dict, Optional


class ParseRequest(BaseModel):
    text: str
    source: Optional[str] = None


class ParseResponse(BaseModel):
    raw_text: str
    clean_text: str


class EmbedRequest(BaseModel):
    text: str


class EmbedResponse(BaseModel):
    embedding: List[float]


class ScoreRequest(BaseModel):
    resume_text: str
    job_description: str
    metadata: Optional[Dict[str, str]] = None


class ScoreResponse(BaseModel):
    ats_score: float
    semantic_score: float
    rank_score: float
    summary: str


class RankRequest(BaseModel):
    job_description: str
    candidates: List[str]


class RankResponse(BaseModel):
    rank_score: float


class IndexRequest(BaseModel):
    resume_id: str
    resume_text: str
    metadata: Optional[Dict[str, str]] = None


class IndexResponse(BaseModel):
    success: bool
    message: str


class SearchRequest(BaseModel):
    job_description: str
    top_k: int = 5


class SearchResult(BaseModel):
    resume_id: str
    score: float
    metadata: Optional[Dict[str, str]] = None
    text: Optional[str] = None


class SearchResponse(BaseModel):
    results: List[SearchResult]
