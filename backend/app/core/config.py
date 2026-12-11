from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = "Atmos AI"
    app_version: str = "0.1.0"
    environment: str = "development"
    debug: bool = True
    weather_api_url: str = "https://api.open-meteo.com/v1/forecast"
    request_timeout: float = 10.0
    default_city: str = "São Paulo"


settings = Settings()
