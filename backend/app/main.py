"""FastAPI application factory and AWS Lambda handler via Mangum."""

from contextlib import asynccontextmanager
from collections.abc import AsyncGenerator

from fastapi import FastAPI
from mangum import Mangum

from app.core.config import get_settings
from app.core.middleware import setup_middleware
from app.routers import health


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Async context manager for startup/shutdown events."""
    yield


def create_app() -> FastAPI:
    """Create and configure the FastAPI application instance."""
    settings = get_settings()

    app = FastAPI(
        title=settings.APP_NAME,
        docs_url=f"{settings.API_V1_PREFIX}/docs",
        openapi_url=f"{settings.API_V1_PREFIX}/openapi.json",
        lifespan=lifespan,
    )

    setup_middleware(app)

    app.include_router(health.router, prefix=settings.API_V1_PREFIX)

    return app


app = create_app()

handler = Mangum(app, lifespan="off")
