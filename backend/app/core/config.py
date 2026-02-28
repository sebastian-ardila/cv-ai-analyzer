"""Centralized settings loaded from environment variables via Pydantic Settings."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from env vars. Required vars have no default."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    APP_NAME: str = "CV Analyzer Pro"
    APP_ENV: str = "development"
    DEBUG: bool = True
    API_V1_PREFIX: str = "/api/v1"

    DATABASE_URL: str
    AWS_REGION: str
    S3_BUCKET_CVS: str

    COGNITO_USER_POOL_ID: str
    COGNITO_APP_CLIENT_ID: str
    COGNITO_DOMAIN: str

    DEFAULT_LLM_MODEL: str = "gemini/gemini-2.0-flash"
    EMBEDDING_MODEL: str = "gemini/text-embedding-004"
    EMBEDDING_DIMENSIONS: int = 768

    MAX_FILES_PER_VACANCY: int = 100
    MAX_FILE_SIZE_MB: int = 10

    CORS_ORIGINS: list[str] = ["http://localhost:5173"]


@lru_cache
def get_settings() -> Settings:
    """Cached singleton. Created once, reused across the app."""
    return Settings()
