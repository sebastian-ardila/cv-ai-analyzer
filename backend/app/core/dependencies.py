"""FastAPI dependency injection wiring (IoC container)."""

from app.core.config import get_settings

settings = get_settings()


# Future dependencies will be registered here:
# - get_storage() -> StorageProtocol
# - get_llm() -> LLMProtocol
# - get_embedder() -> EmbedderProtocol
# - get_extractor() -> ExtractorProtocol
