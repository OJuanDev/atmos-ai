from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


def test_custom_application_settings() -> None:
    settings = Settings(
        app_name="Atmos AI Testing",
        app_version="9.9.9",
        _env_file=None,
    )

    app = create_app(settings)

    with TestClient(app) as client:
        response = client.get("/api/v1/info")

    assert response.status_code == 200

    assert response.json() == {
        "name": "Atmos AI Testing",
        "version": "9.9.9",
    }


def test_custom_api_prefix() -> None:
    settings = Settings(
        api_v1_prefix="/api/testing",
        _env_file=None,
    )

    app = create_app(settings)

    with TestClient(app) as client:
        response = client.get("/api/testing/info")

    assert response.status_code == 200
