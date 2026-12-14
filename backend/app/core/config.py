from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        frozen=True,
    )

    app_name: str = "Atmos AI"
    app_version: str = "0.1.0"

    environment: Literal[
        "development",
        "staging",
        "production",
    ] = Field(
        default="development",
        validation_alias="APP_ENV",
    )

    debug: bool = Field(
        default=False,
        validation_alias="APP_DEBUG",
    )

    api_v1_prefix: str = "/api/v1"

    weather_api_url: str = (
        "https://api.open-meteo.com/v1/forecast"
    )

    request_timeout: float = Field(
        default=10.0,
        gt=0,
        le=60,
    )

    default_city: str = "São Paulo"

    cors_origins: list[str] = Field(
        default_factory=list,
    )

    openai_api_key: SecretStr | None = None

    @model_validator(mode="after")
    def validate_production_settings(self) -> "Settings":
        if self.environment == "production" and self.debug:
            raise ValueError(
                "Debug mode must be disabled in production."
            )

        return self


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()