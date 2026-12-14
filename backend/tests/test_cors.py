from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


def test_allowed_origin() -> None:
    settings = Settings(
        cors_origins=["http://localhost:5173"],
        _env_file=None,
    )

    app = create_app(settings)

    with TestClient(app) as client:
        response = client.options(
            "/api/v1/info",
            headers={
                "Origin": "http://localhost:5173",
                "Access-Control-Request-Method": "GET",
            },
        )

    assert response.status_code == 200

    assert response.headers["access-control-allow-origin"] == "http://localhost:5173"


def test_disallowed_origin() -> None:
    settings = Settings(
        cors_origins=["http://localhost:5173"],
        _env_file=None,
    )

    app = create_app(settings)

    with TestClient(app) as client:
        response = client.options(
            "/api/v1/info",
            headers={
                "Origin": "https://unauthorized.example",
                "Access-Control-Request-Method": "GET",
            },
        )

    assert response.status_code == 400

    assert "access-control-allow-origin" not in response.headers
