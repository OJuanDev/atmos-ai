from typing import Annotated

from fastapi import APIRouter, Path, Query

router = APIRouter(
    prefix="/weather",
    tags=["Weather"],
)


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
