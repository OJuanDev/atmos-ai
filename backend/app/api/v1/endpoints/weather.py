from typing import Annotated

from fastapi import APIRouter, Path, Query

router = APIRouter(
    prefix="/weather",
    tags=["Weather"],
)


# route coordinates
@router.get(
    "/coordinates",
    summary="Get coordinates",
    description="Get coordinates",
)
def get_coordinates(
    latitude: Annotated[
        float,
        Query(
            ge=-90,
            le=90,
            description="Number of latitude",
        ),
    ],
    longitude: Annotated[
        float,
        Query(
            ge=-180,
            le=180,
            description="Number of longitude",
        ),
    ],
    days: Annotated[
        int,
        Query(
            ge=1,
            le=7,
            description="Number of forecast days",
        ),
    ] = 7,
) -> dict[str, str | float | int]:
    return {
        "latitude": latitude,
        "longitude": longitude,
        "days": days,
        "status": "not_implemented",
    }


# route city
@router.get(
    "/{city}",
    summary="Get weather by city",
    description="Preview of the weather forecast endpoint.",
)
def get_weather_by_city(
    city: Annotated[
        str,
        Path(
            min_length=2,
            max_length=100,
            description="City name",
        ),
    ],
    days: Annotated[
        int,
        Query(
            ge=1,
            le=7,
            description="Number of forecast days",
        ),
    ] = 7,
) -> dict[str, str | int]:
    return {
        "city": city,
        "days": days,
        "status": "not_implemented",
        "message": "Weather integration coming soon",
    }
