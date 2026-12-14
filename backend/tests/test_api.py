import pytest
from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app

app = create_app(
    Settings(
        app_name="Atmos AI",
        app_version="0.1.0",
        _env_file=None,
    )
)

client = TestClient(app)


def test_root() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to Atmos AI!",
    }


def test_health_check() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["service"] == "Atmos AI"


def test_application_info() -> None:
    response = client.get("/api/v1/info")

    assert response.status_code == 200

    assert response.json() == {
        "name": "Atmos AI",
        "version": "0.1.0",
    }


def test_weather_default_days() -> None:
    response = client.get("/api/v1/weather/Santos")

    assert response.status_code == 200
    assert response.json()["city"] == "Santos"
    assert response.json()["days"] == 7


def test_weather_custom_days() -> None:
    response = client.get("/api/v1/weather/Santos", params={"days": 3})

    assert response.status_code == 200
    assert response.json()["days"] == 3


@pytest.mark.parametrize(
    "days",
    [0, -1, 8, 30, "banana"],
)
def test_weather_invalid_days(
    days: int | str,
) -> None:
    response = client.get(
        "/api/v1/weather/Santos",
        params={"days": days},
    )

    assert response.status_code == 422


def test_weather_invalid_city() -> None:
    response = client.get("/api/v1/weather/A")

    assert response.status_code == 422


def test_coordinates_valid() -> None:
    response = client.get(
        "/api/v1/weather/coordinates",
        params={"latitude": -23.55, "longitude": -46.63, "days": 5},
    )

    assert response.status_code == 200


def test_coordinates_default_days() -> None:
    response = client.get(
        "/api/v1/weather/coordinates", params={"latitude": -23.55, "longitude": -46.63}
    )

    assert response.status_code == 200
    assert response.json()["days"] == 7


def test_coordinates_invalid_longitude() -> None:
    response = client.get(
        "/api/v1/weather/coordinates",
        params={"latitude": -23.55, "longitude": 190, "days": 5},
    )

    assert response.status_code == 422


def test_coordinates_invalid_latitude() -> None:
    response = client.get(
        "/api/v1/weather/coordinates",
        params={"latitude": 100, "longitude": -46.63, "days": 5},
    )

    assert response.status_code == 422


def test_coordinates_missing_parameters() -> None:
    response = client.get("/api/v1/weather/coordinates")

    assert response.status_code == 422


def test_coordinates_invalid_days() -> None:
    response = client.get(
        "/api/v1/weather/coordinates",
        params={"latitude": -23.55, "longitude": -46.63, "days": 50},
    )

    assert response.status_code == 422
