from fastapi import APIRouter

from app.core.config import settings

router = APIRouter(tags=["Information"])


@router.get("/info")
def get_info() -> dict[str, str | bool]:
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "environment": settings.environment,
        "debug": settings.debug,
    }
