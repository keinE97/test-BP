from functools import lru_cache
from typing import Literal

from pydantic import SecretStr, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Application
    app_name: str = "onboarding-agent"
    app_env: str = "development"
    app_version: str = "1.0.0"
    log_level: str = "INFO"

    # LLM
    llm_provider: Literal["gemini", "bedrock"] = "gemini"
    llm_temperature: float = Field(default=0, ge=0, le=1)
    llm_timeout: int = Field(default=60, gt=0)

    # Gemini
    google_api_key: SecretStr | None = None
    gemini_model: str = "gemini-3.5-flash-lite"

    # AWS
    aws_region: str = "us-east-1"
    bedrock_model_id: str = ""

    # Resilience
    max_retries: int = Field(default=3, ge=0)
    retry_delay: int = Field(default=2, gt=0)
    tool_timeout: int = Field(default=30, gt=0)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()