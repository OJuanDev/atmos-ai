import pytest


@pytest.fixture(autouse=True)
def isolate_environment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    variables = (
        "APP_NAME",
        "APP_VERSION",
        "APP_ENV",
        "APP_DEBUG",
        "API_V1_PREFIX",
        "WEATHER_API_URL",
        "REQUEST_TIMEOUT",
        "DEFAULT_CITY",
        "CORS_ORIGINS",
        "OPENAI_API_KEY",
    )

    for variable in variables:
        monkeypatch.delenv(variable, raising=False)
        monkeypatch.delenv(
            variable.lower(),
            raising=False,
        )
