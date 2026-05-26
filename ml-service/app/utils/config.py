from pydantic import BaseSettings


class Settings(BaseSettings):
    app_name: str = "HireSense AI ML Service"
    version: str = "0.1.0"
    ml_host: str = "0.0.0.0"
    ml_port: int = 8001
    postgres_host: str = "postgres"
    postgres_port: int = 5432
    redis_host: str = "redis"
    redis_port: int = 6379
    qdrant_host: str = "qdrant"
    qdrant_port: int = 6333

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
