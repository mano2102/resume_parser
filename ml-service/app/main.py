from fastapi import FastAPI
from app.api.routes import router
from app.utils.config import Settings

settings = Settings()

app = FastAPI(
    title="HireSense AI ML Service",
    version="0.1.0",
    description="FastAPI microservice for resume parsing, embedding generation, ATS scoring, and ranking."
)

app.include_router(router, prefix="/ml")


@app.get("/health")
def health():
    return {"status": "ok", "service": "ml-service", "version": settings.version}
