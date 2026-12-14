from fastapi import APIRouter

from app.api.dependencies import SettingsDep

router = APIRouter(tags=["Information"])


@router.get(
    "/info",
    summary="Get application information",
)
def get_info(settings: SettingsDep) -> dict[str, str]:
    return {
        "name": settings.app_name,
        "version": settings.app_version,
    }
