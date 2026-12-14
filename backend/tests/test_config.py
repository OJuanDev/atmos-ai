import pytest
from pydantic import ValidationError

from app.core.config import Settings, get_settings


def test_default_settings() -> None:
    settings = Settings(_env_file=None)

    assert settings.app_name == "Atmos AI"
    assert settings.app_version == "0.1.0"
    assert settings.environment == "development"
    assert settings.debug is False


def test_weather_settings() -> None:
    settings = Settings(_env_file=None)

    assert settings.weather_api_url == ("https://api.open-meteo.com/v1/forecast")
    assert settings.request_timeout == 10.0
    assert settings.default_city == "São Paulo"


def test_environment_variables(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv(
        "APP_NAME",
        "Atmos AI Testing",
    )

    monkeypatch.setenv("APP_DEBUG", "true")

    settings = Settings(_env_file=None)

    assert settings.app_name == "Atmos AI Testing"
    assert settings.debug is True


def test_invalid_environment() -> None:
    with pytest.raises(ValidationError):
        Settings(
            APP_ENV="invalid",
            _env_file=None,
        )


@pytest.mark.parametrize(
    "timeout",
    [-10, 0, 61, 100],
)
def test_invalid_timeout(timeout: float) -> None:
    with pytest.raises(ValidationError):
        Settings(
            request_timeout=timeout,
            _env_file=None,
        )


def test_production_debug_disabled() -> None:
    with pytest.raises(ValidationError):
        Settings(
            APP_ENV="production",
            APP_DEBUG=True,
            _env_file=None,
        )


def test_settings_cache() -> None:
    get_settings.cache_clear()

    try:
        first = get_settings()
        second = get_settings()

        assert first is second
    finally:
        get_settings.cache_clear()


def test_secret_is_masked() -> None:
    settings = Settings(
        openai_api_key="example-secret",
        _env_file=None,
    )

    assert settings.openai_api_key is not None

    assert str(settings.openai_api_key) == "**********"

    assert settings.openai_api_key.get_secret_value() == "example-secret"
