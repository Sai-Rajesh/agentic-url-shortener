from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    database_path: str = os.getenv("DATABASE_PATH", "./url_shortener.db")
    base_url: str = os.getenv("BASE_URL", "http://localhost:8000")
    default_ttl_days: int = int(os.getenv("DEFAULT_TTL_DAYS", "365"))
    cache_ttl_seconds: int = int(os.getenv("CACHE_TTL_SECONDS", "60"))
    max_workflow_retries: int = int(os.getenv("MAX_WORKFLOW_RETRIES", "2"))


settings = Settings()
