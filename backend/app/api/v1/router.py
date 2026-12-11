from fastapi import APIRouter

from app.api.v1.endpoints import info, weather

api_router = APIRouter()

api_router.include_router(info.router)
api_router.include_router(weather.router)
