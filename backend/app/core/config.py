from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "Bale Bulk Message Bot"
    environment: str = Field(default="development")
    api_v1_prefix: str = "/api/v1"

    postgres_dsn: str = Field(
        default="postgresql+psycopg://postgres:postgres@db:5432/bale_bulk_message_bot"
    )
    redis_url: str = Field(default="redis://redis:6379/0")
    result_backend_url: str = Field(default="redis://redis:6379/1")

    secret_key: str = Field(default="change-me")
    encryption_key: str = Field(default="change-me-change-me-change-me=")

    default_rate_limit_per_minute: int = 30
    default_burst_limit: int = 5


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
