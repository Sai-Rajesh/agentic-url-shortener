from fastapi import FastAPI
from app.api.routes import router
from app.config import settings
from app.domain.url_service import UrlService
from app.infra.cache import TTLCache
from app.infra.repository import SqliteRepository
from app.orchestration.engine import WorkflowEngine


def create_app(database_path: str | None = None) -> FastAPI:
    app = FastAPI(
        title="Agentic URL Shortener",
        version="0.1.0",
        description="URL shortener plus governed, stateful SDLC orchestration prototype.",
    )
    repo = SqliteRepository(database_path or settings.database_path)
    app.state.url_service = UrlService(repo, TTLCache(settings.cache_ttl_seconds), settings.base_url, settings.default_ttl_days)
    app.state.workflow_engine = WorkflowEngine()

    @app.get("/health")
    def health():
        return {"status": "ok"}

    app.include_router(router)
    return app


app = create_app()
