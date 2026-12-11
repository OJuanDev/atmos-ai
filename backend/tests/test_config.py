from app.core.config import Settings


def test_default_settings() -> None:
    settings = Settings()

    assert settings.app_name == "Atmos AI"
    assert settings.app_version == "0.1.0"
    assert settings.environment == "development"
    assert settings.debug is True
