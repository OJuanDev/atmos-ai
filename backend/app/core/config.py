from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = "Atmos AI"
    app_version: str = "0.1.0"
    environment: str = "development"
    debug: bool = True


settings = Settings()
