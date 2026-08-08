from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    environment: str = "local"
    log_level: str = "INFO"
    default_model_provider: str = "mock"
    aws_region: str = "us-east-1"

    model_config = SettingsConfigDict(env_file=".env", env_prefix="APP_")
