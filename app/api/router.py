from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import settings


def register_routers(app: FastAPI) -> None:
    app.include_router(api_router, prefix=settings.API_V1_PREFIX)
