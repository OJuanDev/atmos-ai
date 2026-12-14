from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware

from app.api.dependencies import SettingsDep
from app.api.v1.router import api_router
from app.core.config import Settings, get_settings


def create_app(
    settings: Settings | None = None,
) -> FastAPI:
    settings = settings or get_settings()

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="Intelligent weather platform powered by AI",
        debug=settings.debug,
    )

    app.dependency_overrides[get_settings] = lambda: settings

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=[
            "GET",
            "POST",
            "PUT",
            "PATCH",
            "DELETE",
            "OPTIONS",
        ],
        allow_headers=["Authorization", "Content-Type"],
    )

    app.include_router(api_router, prefix=settings.api_v1_prefix)

    @app.get(
        "/",
        tags=["General"],
        status_code=status.HTTP_200_OK,
    )
    def root() -> dict[str, str]:
        return {
            "message": "Welcome to Atmos AI!",
        }

    @app.get(
        "/health",
        tags=["Health"],
        status_code=status.HTTP_200_OK,
    )
    def health_check(
        settings: SettingsDep,
    ) -> dict[str, str]:
        return {
            "status": "ok",
            "service": settings.app_name,
        }

    return app


app = create_app()
